"""Tester med syntetisk API-data (ingen nätverkstrafik). Kör: python -m pytest -q"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from pmscan.common import Event, Market, taker_fee
from pmscan.config import CONFIG
from pmscan import engine
from pmscan.paper import Store, settle_payout
from pmscan.report import build
from pmscan.strategies import ladder, me_all_no, me_all_yes

FUT = "2099-01-01T00:00:00Z"
SOON = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 10 * 86400))


def mk(id, yb, ya, **kw):
    return Market("kalshi", id, id, yb, ya, round(1 - ya, 4) if ya else None,
                  round(1 - yb, 4) if yb else None, 1000, 1000, fee_rate=0.07, **kw)


# ---------- avgifter ----------
def test_kalshi_fee_rounding():
    assert taker_fee(0.5, 100, 0.07, True) == 1.75
    assert taker_fee(0.5, 1, 0.07, True) == 0.02      # 0.0175 -> 2 cent
    assert taker_fee(0.10, 100, 0.07, True) == 0.63
    assert abs(taker_fee(0.5, 100, 0.05, False) - 1.25) < 1e-9


# ---------- detektorer ----------
def test_all_no_found_when_yes_bids_sum_over_one():
    ev = Event("kalshi", "E", "E", True, [mk("A", .50, .52), mk("B", .40, .42), mk("C", .20, .22)])
    o = me_all_no(ev, 25)
    assert o and o.payout_worst == 2
    # vinst/paket = 0.5+0.4+0.2-1 - avgifter = 0.10 - avgifter
    assert 0 < o.unit_edge() < 0.10


def test_all_no_none_when_consistent():
    ev = Event("kalshi", "E", "E", True, [mk("A", .50, .52), mk("B", .30, .32), mk("C", .15, .17)])
    assert me_all_no(ev, 25) is None


def test_all_no_needs_mutual_exclusivity():
    ev = Event("kalshi", "E", "E", False, [mk("A", .50, .52), mk("B", .40, .42), mk("C", .20, .22)])
    assert me_all_no(ev, 25) is None


def test_all_yes_flagged():
    ev = Event("kalshi", "E", "E", True, [mk("A", .40, .42), mk("B", .30, .32), mk("C", .10, .12)])
    o = me_all_yes(ev, 25)
    assert o and o.payout_worst == 0.0 and o.flags


def test_ladder_greater():
    a = mk("GT90", .50, .52, strike_type="greater", floor_strike=90)
    b = mk("GT100", .60, .62, strike_type="greater", floor_strike=100)  # felprissatt: högre tröskel dyrare
    o = ladder(Event("kalshi", "E", "E", False, [a, b]))
    assert o
    sides = {(l.market_id, l.side) for l in o.legs}
    assert sides == {("GT90", "yes"), ("GT100", "no")}
    # 0.52 + (1-0.60) = 0.92 < 1
    assert abs(sum(l.price for l in o.legs) - 0.92) < 1e-9


def test_ladder_less():
    a = mk("LT90", .60, .62, strike_type="less", cap_strike=90)   # felprissatt
    b = mk("LT100", .50, .52, strike_type="less", cap_strike=100)
    o = ladder(Event("kalshi", "E", "E", False, [a, b]))
    assert {(l.market_id, l.side) for l in o.legs} == {("LT100", "yes"), ("LT90", "no")}


def test_ladder_ignores_different_underlyings():
    # Två lag i samma spread-event: inte jämförbara
    a = mk("KC4", .50, .52, strike_type="greater", floor_strike=3.5, group="KC")
    b = mk("LAR17", .60, .62, strike_type="greater", floor_strike=16.5, group="LAR")
    assert ladder(Event("kalshi", "E", "E", False, [a, b])) is None
    b.group = "KC"
    assert ladder(Event("kalshi", "E", "E", False, [a, b])) is not None


def test_kalshi_group_from_custom_strike():
    from pmscan.kalshi import _group
    assert _group({"custom_strike": {"football_team": "x"}}) == '{"football_team": "x"}'
    assert _group({"yes_sub_title": "Blake Corum: 40+"}) == _group({"yes_sub_title": "Blake Corum: 110+"})


def test_ladder_consistent_none():
    a = mk("GT90", .60, .62, strike_type="greater", floor_strike=90)
    b = mk("GT100", .40, .42, strike_type="greater", floor_strike=100)
    assert ladder(Event("kalshi", "E", "E", False, [a, b])) is None


def test_settle_payout():
    legs = [{"market_id": "A", "side": "no"}, {"market_id": "B", "side": "no"}, {"market_id": "C", "side": "no"}]
    assert settle_payout(legs, 10, {"A": 1.0, "B": 0.0, "C": 0.0}) == 20
    assert settle_payout(legs, 10, {"A": 1.0, "B": None, "C": 0.0}) is None


# ---------- hela flödet mot falska API:er ----------
class FakeHttp:
    def __init__(self, routes):
        self.routes = routes
        self.calls = []

    def get_json(self, url, params=None):
        self.calls.append((url, params))
        for frag, fn in self.routes:
            if frag in url:
                return fn(url, params or {})
        raise AssertionError(f"ingen route för {url}")


def kmkt(t, yb, ya, ybs=500, yas=500, **kw):
    d = {"ticker": t, "status": "active", "yes_bid_dollars": f"{yb:.4f}", "yes_ask_dollars": f"{ya:.4f}",
         "no_bid_dollars": f"{1-ya:.4f}", "no_ask_dollars": f"{1-yb:.4f}",
         "yes_bid_size_fp": str(ybs), "yes_ask_size_fp": str(yas), "close_time": SOON,
         "yes_sub_title": t}
    d.update(kw)
    return d


KALSHI_STATE = {"resolved": {}}


def kalshi_routes():
    me = [kmkt("ME-A", .55, .57), kmkt("ME-B", .35, .37), kmkt("ME-C", .20, .22)]
    lad = [kmkt("LAD-90", .50, .52, strike_type="greater", floor_strike=90),
           kmkt("LAD-100", .60, .62, strike_type="greater", floor_strike=100)]
    allm = {m["ticker"]: m for m in me + lad}
    events = [
        {"event_ticker": "ME", "series_ticker": "SER", "title": "Vem vinner?", "mutually_exclusive": True, "markets": me},
        {"event_ticker": "LAD", "series_ticker": "SER", "title": "BTC över?", "mutually_exclusive": False, "markets": lad},
    ]

    def market(url, p):
        t = url.rsplit("/", 1)[1]
        m = dict(allm[t])
        if t in KALSHI_STATE["resolved"]:
            m.update(status="finalized", result=KALSHI_STATE["resolved"][t])
        return {"market": m}

    return [
        ("/events", lambda u, p: {"events": events, "cursor": ""}),
        ("/series/", lambda u, p: {"series": {"fee_multiplier": 1, "fee_type": "quadratic"}}),
        ("/markets/", market),
        ("/markets", lambda u, p: {"markets": [allm[t] for t in p["tickers"].split(",")]}),
    ]


def test_end_to_end_kalshi(tmp_path):
    cfg = dict(CONFIG, venues=["kalshi"], db_path=str(tmp_path / "t.sqlite"), min_roi=0.0, min_profit_usd=0.0)
    store = Store(cfg["db_path"])
    from pmscan.kalshi import Kalshi
    k = Kalshi(FakeHttp(kalshi_routes()), cfg)
    engine.scan_venue("kalshi", k, store, cfg)
    trades = store.open_trades()
    strategies = sorted(t["strategy"] for t in trades)
    assert strategies == ["ME_ALLA_NEJ", "TRAPPA"]
    # Andra skanningen ska inte öppna dubletter
    engine.scan_venue("kalshi", k, store, cfg)
    assert len(store.open_trades()) == 2

    KALSHI_STATE["resolved"] = {"ME-A": "yes", "ME-B": "no", "ME-C": "no", "LAD-90": "yes", "LAD-100": "no"}
    engine.settle_all({"kalshi": k}, store)
    settled = store.db.execute("SELECT * FROM trades WHERE status='settled'").fetchall()
    assert len(settled) == 2
    for t in settled:
        assert t["pnl"] > 0, (t["strategy"], t["pnl"])
    txt = build(store)
    assert "ME_ALLA_NEJ" in txt and "TRAPPA" in txt
    print(txt)


def test_end_to_end_polymarket(tmp_path):
    cfg = dict(CONFIG, venues=["polymarket"], db_path=str(tmp_path / "p.sqlite"), min_roi=0.0, min_profit_usd=0.0)
    mk_ = lambda i, bb, ba: {"id": i, "question": f"Q{i}", "groupItemTitle": f"Kandidat {i}",
                             "bestBid": bb, "bestAsk": ba, "active": True, "closed": False,
                             "acceptingOrders": True, "enableOrderBook": True,
                             "clobTokenIds": json.dumps([f"y{i}", f"n{i}"]),
                             "outcomes": json.dumps(["Yes", "No"]), "endDate": SOON,
                             "feesEnabled": True, "feeSchedule": {"rate": 0.01}}
    ev = {"id": "77", "slug": "val", "title": "Valet", "negRisk": True,
          "markets": [mk_("1", .60, .61), mk_("2", .30, .31), mk_("3", .18, .19)]}
    books = {"y1": (.60, .61), "y2": (.30, .31), "y3": (.18, .19)}

    def book(u, p):
        bb, ba = books[p["token_id"]]
        return {"bids": [{"price": str(bb - .01), "size": "50"}, {"price": str(bb), "size": "200"}],
                "asks": [{"price": str(ba + .01), "size": "50"}, {"price": str(ba), "size": "300"}]}

    res = {"1": ["0", "1"], "2": ["1", "0"], "3": ["0", "1"]}

    def market(u, p):
        i = u.rsplit("/", 1)[1]
        return {"id": i, "closed": True, "outcomePrices": json.dumps(res[i]), "outcomes": json.dumps(["Yes", "No"])}

    http = FakeHttp([
        ("/events", lambda u, p: [ev] if p.get("offset", 0) == 0 else []),
        ("/book", book),
        ("/markets/", market),
    ])
    from pmscan.polymarket import Polymarket
    pm = Polymarket(http, cfg)
    store = Store(cfg["db_path"])
    engine.scan_venue("polymarket", pm, store, cfg)
    t = store.open_trades()
    assert [x["strategy"] for x in t] == ["ME_ALLA_NEJ"]
    # summan av JA-bud = 1.08 -> NEJ på alla 3 kostar 1.92 per paket, betalar 2
    assert t[0]["qty"] == 52   # 100 $ / 1.92
    engine.settle_all({"polymarket": pm}, store)
    s = store.db.execute("SELECT * FROM trades").fetchone()
    assert s["status"] == "settled" and s["payout_actual"] == 104 and s["pnl"] > 0
