from __future__ import annotations

import json
import logging
import signal
import time

from .common import Http
from .kalshi import Kalshi
from .paper import Store, settle_payout
from .polymarket import Polymarket
from .mm import MM
from .strategies import detect, rebuild

log = logging.getLogger("pmscan")


def make_clients(cfg: dict) -> dict:
    http = Http(cfg["http_timeout_s"], cfg["http_min_interval_s"])
    all_ = {"kalshi": Kalshi(http, cfg), "polymarket": Polymarket(http, cfg)}
    return {v: all_[v] for v in cfg["venues"]}


def scan_venue(name: str, client, store: Store, cfg: dict) -> None:
    t0 = time.time()
    try:
        events = client.fetch_events()
    except Exception as e:  # noqa: BLE001
        log.error("%s: hämtning misslyckades: %s", name, e)
        store.add_scan(name, 0, 0, 0, 0, time.time() - t0, str(e))
        return []

    horizon = time.time() + cfg["max_days_to_close"] * 86400
    candidates = []
    for ev in events:
        for opp in detect(ev, cfg["max_legs"]):
            if opp.close_ts and opp.close_ts > horizon:
                continue
            candidates.append((ev, opp))

    scan_id = store.add_scan(name, len(events), sum(len(e.markets) for e in events),
                             len(candidates), 0, 0)
    confirmed = opened = 0
    for ev, opp in candidates:
        try:
            fresh = client.refresh(ev, [l.market_id for l in opp.legs])
        except Exception as e:  # noqa: BLE001
            log.warning("Kunde inte bekräfta %s: %s", opp.key, e)
            continue
        live = rebuild(opp, fresh)
        if live is None or live.unit_edge() <= 0:
            continue
        qty = live.max_qty(cfg["paper_max_stake_usd"])
        if qty < 1:
            continue
        res = live.evaluate(qty, cfg["paper_slippage_per_leg"])
        slip = live.evaluate(qty, cfg["paper_slippage_per_leg"] + 0.01)
        if res["roi_assumed"] < cfg["min_roi"] or res["profit_assumed"] < cfg["min_profit_usd"]:
            continue
        confirmed += 1
        store.add_sighting(scan_id, live, res, slip)
        log.info("MÖJLIGHET %s %s | %s | %d ben x %d | kostnad %.2f | vinst %.2f (%.1f%%)%s",
                 name, live.strategy, live.event_title[:60], len(live.legs), qty,
                 res["cost"], res["profit_assumed"], 100 * res["roi_assumed"],
                 f" [{','.join(live.flags)}]" if live.flags else "")

        if live.flags and not cfg["paper_trade_unverified"]:
            continue
        if store.has_open(live):
            continue
        if store.open_exposure(live.venue, live.strategy) + res["cost"] > cfg["paper_max_open_exposure_usd"]:
            log.debug("Exponeringstak nått för %s/%s", live.venue, live.strategy)
            continue
        store.open_trade(live, res)
        opened += 1

    store.db.execute("UPDATE scans SET confirmed=?, duration_s=? WHERE id=?",
                     (confirmed, time.time() - t0, scan_id))
    store.db.commit()
    log.info("%s: %d event, %d kandidater, %d bekräftade, %d nya pappersaffärer (%.0fs)",
             name, len(events), len(candidates), confirmed, opened, time.time() - t0)
    return events


def mm_step(name: str, client, events, store: Store, cfg: dict) -> None:
    if not cfg.get("mm_enabled") or not events:
        return
    try:
        MM(store, cfg).step(name, client, events)
    except Exception:  # noqa: BLE001  (MM får aldrig stoppa skannern)
        log.exception("%s: MM-simuleringen misslyckades", name)


def settle_all(clients: dict, store: Store) -> None:
    cache: dict[tuple[str, str], object] = {}
    n = 0
    for t in store.open_trades():
        client = clients.get(t["venue"])
        if client is None:
            continue
        legs = json.loads(t["legs_json"])
        vals = {}
        for l in legs:
            k = (t["venue"], l["market_id"])
            if k not in cache:
                try:
                    cache[k] = client.resolution(l["market_id"])
                except Exception as e:  # noqa: BLE001
                    log.debug("Avräkning %s: %s", k, e)
                    cache[k] = None
            vals[l["market_id"]] = cache[k]
        payout = settle_payout(legs, t["qty"], vals)
        if payout is not None:
            store.settle(t["id"], payout)
            n += 1
            log.info("AVRÄKNAD %s %s: utbetalning %.2f, P&L %.2f",
                     t["strategy"], t["event_title"][:60], payout, payout - t["cost"])
    log.info("Avräkning klar: %d affärer avgjorda", n)


def run_once(cfg: dict, settle: bool = True) -> None:
    store = Store(cfg["db_path"])
    clients = make_clients(cfg)
    for name, c in clients.items():
        events = scan_venue(name, c, store, cfg)
        mm_step(name, c, events, store, cfg)
    if settle:
        settle_all(clients, store)


def run_loop(cfg: dict) -> None:
    store = Store(cfg["db_path"])
    clients = make_clients(cfg)
    stop = {"flag": False}

    def _stop(*_):
        stop["flag"] = True
        log.info("Stoppar efter pågående skanning ...")

    signal.signal(signal.SIGINT, _stop)
    try:
        signal.signal(signal.SIGTERM, _stop)
    except (AttributeError, ValueError):
        pass

    i = 0
    while not stop["flag"]:
        t0 = time.time()
        for name, c in clients.items():
            if stop["flag"]:
                break
            events = scan_venue(name, c, store, cfg)
            mm_step(name, c, events, store, cfg)
        i += 1
        if i % cfg["settle_every_n_scans"] == 0:
            settle_all(clients, store)
        wait = cfg["scan_interval_s"] - (time.time() - t0)
        while wait > 0 and not stop["flag"]:
            time.sleep(min(wait, 1))
            wait -= 1
