"""Realtidstest av market making på Polymarket, på papper.

Roboten lyssnar på Polymarkets öppna marknadsflöde (websocket) och håller virtuella
köp- och säljbud i upp till ~30 marknader. Buden flyttas vid varje ändring i boken,
dras tillbaka vid snabba prisrörelser och passerar en riskgrind med spärrarna från
planen. Ett bud räknas som fyllt när ett riktigt avslut sker till vårt pris eller sämre
(efter en antagen fördröjning innan budet gäller).

Allt sparas i rt.sqlite. Inga riktiga order läggs; koden har ingen orderdel alls.
"""
from __future__ import annotations

import asyncio
import json
import logging
import math
import re
import sqlite3
import time
from collections import deque
from dataclasses import dataclass, field
from typing import Optional

from .common import Http, dig, fnum, maybe_json, parse_ts

log = logging.getLogger("pmscan.rt")

GAMMA = "https://gamma-api.polymarket.com"
WS_URL = "wss://ws-subscriptions-clob.polymarket.com/ws/market"

SCHEMA = """
CREATE TABLE IF NOT EXISTS rt_fills(ts REAL, market_id TEXT, title TEXT, side TEXT, price REAL,
  qty REAL, mid REAL, edge REAL, improved INTEGER);
CREATE TABLE IF NOT EXISTS rt_positions(market_id TEXT PRIMARY KEY, title TEXT, token_yes TEXT,
  token_no TEXT, tick REAL, close_ts REAL, pos REAL DEFAULT 0, cash REAL DEFAULT 0,
  fees REAL DEFAULT 0, mark REAL, settled INTEGER DEFAULT 0, settle_value REAL, updated REAL);
CREATE TABLE IF NOT EXISTS rt_snapshots(ts REAL, pnl REAL, exposure REAL, open_positions INTEGER,
  quoted INTEGER, day_pnl REAL);
CREATE TABLE IF NOT EXISTS rt_events(ts REAL, kind TEXT, market_id TEXT, detail TEXT);
CREATE TABLE IF NOT EXISTS rt_runs(start REAL, end REAL, msgs INTEGER, trades INTEGER,
  fills INTEGER, markets INTEGER, note TEXT);
CREATE TABLE IF NOT EXISTS rt_state(key TEXT PRIMARY KEY, value TEXT);
"""

EXCLUDE_RX = re.compile(
    r"\b(?:vs\.?|match|game \d|super bowl|world cup|league|playoffs?|grand prix|"
    r"elections?|president|senate|trump|biden|governor|mayor|parliament|minister|"
    r"war|ceasefire|military|invade|invasion|truth social|tweets?)\b", re.I)


def round_tick(p: float, tick: float, down: bool) -> float:
    n = p / tick
    n = math.floor(n + 1e-9) if down else math.ceil(n - 1e-9)
    return round(n * tick, 6)


# ------------------------------------------------------------------ datatyper
@dataclass
class Quote:
    side: str            # "buy" | "sell" (av JA)
    price: float
    size: float
    active_from: float   # gäller från denna tid (fördröjning)
    improved: bool       # låg vi ensamma bättre än bästa pris när budet lades?
    filled: float = 0.0

    @property
    def remaining(self) -> float:
        return self.size - self.filled


@dataclass
class Mkt:
    market_id: str
    title: str
    token_yes: str
    token_no: Optional[str]
    tick: float
    close_ts: Optional[float]
    bids: dict = field(default_factory=dict)
    asks: dict = field(default_factory=dict)
    best_bid: Optional[float] = None
    best_ask: Optional[float] = None
    mids: deque = field(default_factory=lambda: deque(maxlen=200))
    quotes: dict = field(default_factory=dict)   # side -> Quote
    pulled_until: float = 0.0
    pos: float = 0.0
    cash: float = 0.0
    fees: float = 0.0
    mark: Optional[float] = None

    @property
    def mid(self) -> Optional[float]:
        if self.best_bid is None or self.best_ask is None:
            return None
        return (self.best_bid + self.best_ask) / 2

    def recompute_best(self):
        self.best_bid = max(self.bids) if self.bids else None
        self.best_ask = min(self.asks) if self.asks else None

    def exposure(self) -> float:
        m = self.mark if self.mark is not None else 0.5
        return self.pos * m if self.pos > 0 else -self.pos * (1 - m)

    def pnl(self) -> float:
        m = self.mark if self.mark is not None else 0.5
        return self.cash + self.pos * m - self.fees


# ------------------------------------------------------------------ motor
class Engine:
    """All logik, utan nätverk, så den går att testa med påhittade meddelanden."""

    def __init__(self, db: sqlite3.Connection, cfg: dict):
        self.db = db
        self.cfg = cfg
        db.executescript(SCHEMA)
        self.mkts: dict[str, Mkt] = {}
        self.by_token: dict[str, tuple[Mkt, bool]] = {}   # token -> (marknad, är_ja)
        self.halted = self._state("halted") == "1"
        self.peak = float(self._state("peak") or 0.0)
        self.day = self._state("day") or ""
        self.day_start_pnl = float(self._state("day_start_pnl") or 0.0)
        self.paused_day = self._state("paused_day") or ""
        self.n_msgs = self.n_trades = self.n_fills = 0
        self.seen_tx: set = set()
        self.last_msg = time.time()

    # ---------- tillstånd ----------
    def _state(self, k):
        r = self.db.execute("SELECT value FROM rt_state WHERE key=?", (k,)).fetchone()
        return r[0] if r else None

    def _set_state(self, k, v):
        self.db.execute("INSERT INTO rt_state VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                        (k, str(v)))

    def event(self, now, kind, market_id=None, detail=""):
        self.db.execute("INSERT INTO rt_events VALUES(?,?,?,?)", (now, kind, market_id, detail))
        log.info("%s %s %s", kind, market_id or "", detail)

    # ---------- marknader ----------
    def add_market(self, info: dict):
        r = self.db.execute("SELECT * FROM rt_positions WHERE market_id=?", (info["market_id"],)).fetchone()
        m = Mkt(info["market_id"], info["title"], info["token_yes"], info.get("token_no"),
                info.get("tick") or 0.01, info.get("close_ts"))
        # Ladda tidigare position. En marknad som bara "stängdes" utan lager (settle_value NULL)
        # öppnas igen med sitt realiserade resultat kvar.
        if r and (not r[10] or r[11] is None):
            m.pos, m.cash, m.fees, m.mark = r[6], r[7], r[8], r[9]
            self.db.execute("UPDATE rt_positions SET settled=0 WHERE market_id=?", (m.market_id,))
        self.mkts[m.market_id] = m
        self.by_token[m.token_yes] = (m, True)
        if m.token_no:
            self.by_token[m.token_no] = (m, False)
        self.db.execute(
            "INSERT INTO rt_positions(market_id,title,token_yes,token_no,tick,close_ts,updated) VALUES(?,?,?,?,?,?,?) "
            "ON CONFLICT(market_id) DO UPDATE SET title=excluded.title, tick=excluded.tick, close_ts=excluded.close_ts",
            (m.market_id, m.title, m.token_yes, m.token_no, m.tick, m.close_ts, time.time()))

    def tokens(self) -> list[str]:
        return list(self.by_token)

    # ---------- P&L och risk ----------
    def total_pnl(self) -> float:
        settled = self.db.execute("SELECT COALESCE(SUM(cash - fees),0) FROM rt_positions WHERE settled=1").fetchone()[0]
        return settled + sum(m.pnl() for m in self.mkts.values()) + self._unwatched_pnl()

    def _unwatched_pnl(self) -> float:
        ids = list(self.mkts)
        q = "SELECT COALESCE(SUM(cash + pos*COALESCE(mark,0.5) - fees),0) FROM rt_positions WHERE settled=0"
        if ids:
            q += " AND market_id NOT IN (%s)" % ",".join("?" * len(ids))
        return self.db.execute(q, ids).fetchone()[0]

    def total_exposure(self) -> float:
        """Exponering i bevakade marknader + lager i marknader som inte bevakas just nu."""
        ids = list(self.mkts)
        q = ("SELECT COALESCE(SUM(CASE WHEN pos>0 THEN pos*COALESCE(mark,0.5) "
             "ELSE -pos*(1-COALESCE(mark,0.5)) END),0) FROM rt_positions WHERE settled=0")
        if ids:
            q += " AND market_id NOT IN (%s)" % ",".join("?" * len(ids))
        return sum(m.exposure() for m in self.mkts.values()) + self.db.execute(q, ids).fetchone()[0]

    def check_risk(self, now: float) -> None:
        day = time.strftime("%Y-%m-%d", time.gmtime(now))
        pnl = self.total_pnl()
        if day != self.day:
            self.day, self.day_start_pnl = day, pnl
            self._set_state("day", day)
            self._set_state("day_start_pnl", pnl)
        if pnl > self.peak:
            self.peak = pnl
            self._set_state("peak", pnl)
        if not self.halted and self.peak - pnl > self.cfg["rt_max_drawdown_usd"]:
            self.halted = True
            self._set_state("halted", "1")
            self.pull_all(now, "nedgång från topp")
            self.event(now, "STOPP", None, f"nedgång {self.peak - pnl:.2f} $ från topp {self.peak:.2f} $")
        if self.paused_day != day and pnl - self.day_start_pnl < -self.cfg["rt_daily_loss_usd"]:
            self.paused_day = day
            self._set_state("paused_day", day)
            self.pull_all(now, "daglig förlustgräns")
            self.event(now, "DAGSPAUS", None, f"dagens resultat {pnl - self.day_start_pnl:.2f} $")

    def trading_allowed(self) -> bool:
        return not self.halted and not (self.paused_day and self.paused_day == self.day)

    def pull_all(self, now, why):
        for m in self.mkts.values():
            m.quotes.clear()

    # ---------- budlogik ----------
    def requote(self, m: Mkt, now: float) -> None:
        cfg = self.cfg
        mid = m.mid
        if mid is None or not self.trading_allowed() or now < m.pulled_until:
            m.quotes.clear()
            return
        m.mark = mid
        spread = m.best_ask - m.best_bid
        if spread < 3 * m.tick - 1e-9 or not (cfg["rt_mid_range"][0] <= mid <= cfg["rt_mid_range"][1]):
            m.quotes.clear()
            return
        inv_usd = m.pos * mid if m.pos > 0 else m.pos * (1 - mid)       # tecken = riktning
        skew = cfg["rt_skew_per_usd"] * inv_usd
        # ett prissteg innanför bästa bud/utbud (spreaden är minst 3 steg, så vi ligger kvar på rätt sida om mitten)
        bid = round_tick(m.best_bid + m.tick - skew, m.tick, down=True)
        ask = round_tick(m.best_ask - m.tick - skew, m.tick, down=False)
        # rimligt pris och aldrig korsa boken
        bid = min(bid, m.best_ask - m.tick)
        ask = max(ask, m.best_bid + m.tick)
        want = {}
        if cfg["rt_price_floor"] <= bid <= cfg["rt_price_cap"]:
            want["buy"] = bid
        if cfg["rt_price_floor"] <= ask <= cfg["rt_price_cap"] and ask > bid:
            want["sell"] = ask
        # positionsgränser
        # positionsgränser: bud som ökar lagret stoppas om gränsen skulle passeras
        order, total = cfg["rt_order_usd"], self.total_exposure()
        if "buy" in want and m.pos >= 0 and (m.pos * mid + order > cfg["rt_max_pos_usd"] or total + order > cfg["rt_max_total_usd"]):
            del want["buy"]
        if "sell" in want and m.pos <= 0 and (-m.pos * (1 - mid) + order > cfg["rt_max_pos_usd"] or total + order > cfg["rt_max_total_usd"]):
            del want["sell"]
        for side in ("buy", "sell"):
            if side not in want:
                m.quotes.pop(side, None)
                continue
            p = want[side]
            q = m.quotes.get(side)
            if q and abs(q.price - p) < 1e-9:
                continue    # oförändrat bud behåller sin plats
            # storlek: max orderstorlek, och bud som minskar lagret får stänga positionen
            unit = p if side == "buy" else (1 - p)
            size = math.floor(cfg["rt_order_usd"] / max(unit, 1e-6))
            if size < 1:
                m.quotes.pop(side, None)
                continue
            improved = (p > m.best_bid + 1e-9) if side == "buy" else (p < m.best_ask - 1e-9)
            m.quotes[side] = Quote(side, p, size, now + cfg["rt_latency_s"], improved)

    def check_fast_move(self, m: Mkt, now: float) -> None:
        mid = m.mid
        if mid is None:
            return
        m.mids.append((now, mid))
        w = self.cfg["rt_fast_window_s"]
        old = [x for t, x in m.mids if now - t <= w]
        if old and max(old) - min(old) > self.cfg["rt_fast_move"] + 1e-9 and now >= m.pulled_until:
            m.pulled_until = now + self.cfg["rt_pull_s"]
            m.quotes.clear()
            self.event(now, "DRAGNING", m.market_id, f"mittpris {min(old):.3f}-{max(old):.3f} på {w}s")

    # ---------- meddelanden ----------
    def on_message(self, msg: dict, now: float) -> None:
        self.n_msgs += 1
        self.last_msg = now
        et = msg.get("event_type")
        if et == "book":
            hit = self.by_token.get(msg.get("asset_id"))
            if not hit or not hit[1]:
                return
            m = hit[0]
            m.bids = {fnum(x["price"]): fnum(x["size"]) for x in msg.get("bids", []) if fnum(x.get("size"))}
            m.asks = {fnum(x["price"]): fnum(x["size"]) for x in msg.get("asks", []) if fnum(x.get("size"))}
            m.recompute_best()
            self.check_fast_move(m, now)
            self.requote(m, now)
        elif et == "price_change":
            touched = set()
            for ch in msg.get("price_changes") or []:
                hit = self.by_token.get(ch.get("asset_id"))
                if not hit or not hit[1]:
                    continue
                m = hit[0]
                p, sz = fnum(ch.get("price")), fnum(ch.get("size"))
                book = m.bids if str(ch.get("side")).upper() == "BUY" else m.asks
                if p is not None:
                    if sz:
                        book[p] = sz
                    else:
                        book.pop(p, None)
                m.recompute_best()
                bb, ba = fnum(ch.get("best_bid")), fnum(ch.get("best_ask"))
                if bb is not None and ba is not None and 0 < bb < ba < 1:
                    m.best_bid, m.best_ask = bb, ba
                touched.add(m.market_id)
            for mid in touched:
                m = self.mkts[mid]
                self.check_fast_move(m, now)
                self.requote(m, now)
        elif et == "best_bid_ask":
            hit = self.by_token.get(msg.get("asset_id"))
            if hit and hit[1]:
                m = hit[0]
                bb, ba = fnum(msg.get("best_bid")), fnum(msg.get("best_ask"))
                if bb is not None and ba is not None and 0 < bb < ba < 1:
                    m.best_bid, m.best_ask = bb, ba
                    self.check_fast_move(m, now)
                    self.requote(m, now)
        elif et == "tick_size_change":
            hit = self.by_token.get(msg.get("asset_id"))
            if hit:
                hit[0].tick = fnum(msg.get("new_tick_size")) or hit[0].tick
        elif et == "last_trade_price":
            self.on_trade(msg, now)

    def on_trade(self, msg: dict, now: float) -> None:
        hit = self.by_token.get(msg.get("asset_id"))
        if not hit:
            return
        m, is_yes = hit
        tx = msg.get("transaction_hash")
        if tx:
            key = (tx, m.market_id)
            if key in self.seen_tx:
                return       # samma avslut rapporterat på båda tokens räknas en gång
            self.seen_tx.add(key)
        price, size = fnum(msg.get("price")), fnum(msg.get("size"))
        if price is None or not size:
            return
        self.n_trades += 1
        yes_price = price if is_yes else round(1 - price, 6)
        # Riktning: avgörs av var avslutet ligger i boken; sidfältet används bara som reserv
        if m.best_ask is not None and yes_price >= m.best_ask - 1e-9:
            taker_buys_yes = True
        elif m.best_bid is not None and yes_price <= m.best_bid + 1e-9:
            taker_buys_yes = False
        else:
            buy = str(msg.get("side", "")).upper() == "BUY"
            taker_buys_yes = buy if is_yes else not buy
        mid = m.mid
        for side, q in list(m.quotes.items()):
            if q.remaining <= 1e-9 or now < q.active_from:
                continue
            if side == "buy" and not taker_buys_yes:
                hit_ = yes_price < q.price - 1e-9 or (q.improved and yes_price <= q.price + 1e-9)
            elif side == "sell" and taker_buys_yes:
                hit_ = yes_price > q.price + 1e-9 or (q.improved and yes_price >= q.price - 1e-9)
            else:
                continue
            if not hit_:
                continue
            qty = min(q.remaining, size)
            q.filled += qty
            sign = 1 if side == "buy" else -1
            m.pos += sign * qty
            m.cash -= sign * qty * q.price
            edge = ((mid - q.price) if sign == 1 else (q.price - mid)) * qty if mid is not None else 0.0
            self.db.execute("INSERT INTO rt_fills VALUES(?,?,?,?,?,?,?,?,?)",
                            (now, m.market_id, m.title, side, q.price, qty, mid, edge, int(q.improved)))
            self.n_fills += 1
            if q.remaining <= 1e-9:
                m.quotes.pop(side, None)
            self.requote(m, now)   # nytt bud efter fyllnad (ev. med annan lutning)
            break

    # ---------- periodiskt ----------
    def tick(self, now: float) -> None:
        if now - self.last_msg > self.cfg["rt_stale_s"]:
            if any(m.quotes for m in self.mkts.values()):
                self.pull_all(now, "gammal data")
                self.event(now, "GAMMAL_DATA", None, f"{now - self.last_msg:.0f}s utan meddelande")
        for m in self.mkts.values():
            if m.pulled_until and now >= m.pulled_until and not m.quotes:
                m.pulled_until = 0.0
                self.requote(m, now)
        self.check_risk(now)

    def snapshot(self, now: float) -> None:
        for m in self.mkts.values():
            self.db.execute(
                "UPDATE rt_positions SET pos=?, cash=?, fees=?, mark=?, updated=? WHERE market_id=?",
                (m.pos, m.cash, m.fees, m.mark, now, m.market_id))
        pnl = self.total_pnl()
        open_ = sum(1 for m in self.mkts.values() if abs(m.pos) > 1e-9)
        quoted = sum(1 for m in self.mkts.values() if m.quotes)
        self.db.execute("INSERT INTO rt_snapshots VALUES(?,?,?,?,?,?)",
                        (now, pnl, self.total_exposure(), open_, quoted, pnl - self.day_start_pnl))
        self.db.commit()


# ------------------------------------------------------------------ urval
def _excluded(ev: dict, cfg: dict) -> bool:
    tags = {str(t.get("slug") or t.get("label") or "").lower() for t in ev.get("tags") or []}
    if tags & set(cfg["rt_exclude_tags"]):
        return True
    return bool(EXCLUDE_RX.search(ev.get("title", "") or "")) if EXCLUDE_RX.pattern else False


def select_universe(http: Http, cfg: dict, db: sqlite3.Connection, now: float) -> list[dict]:
    lo, hi = cfg["rt_mid_range"]
    t_min = now + cfg["rt_min_days_to_close"] * 86400
    t_max = now + cfg["rt_max_days_to_close"] * 86400
    held = {r[0] for r in db.execute("SELECT market_id FROM rt_positions WHERE settled=0 AND ABS(pos)>1e-9")}
    cand, kept = [], []
    for off in (0, 100, 200, 300):
        d = http.get_json(f"{GAMMA}/events", {"closed": "false", "active": "true", "order": "volume24hr",
                                               "ascending": "false", "limit": 100, "offset": off})
        evs = d if isinstance(d, list) else d.get("events") or d.get("data") or []
        for ev in evs:
            excl = _excluded(ev, cfg)
            for mk in ev.get("markets") or []:
                mid_ = str(mk.get("id"))
                if dig(mk, "closed") or dig(mk, "acceptingOrders") is False or dig(mk, "enableOrderBook") is False:
                    continue
                tokens = maybe_json(mk.get("clobTokenIds")) or []
                outcomes = maybe_json(mk.get("outcomes")) or ["Yes", "No"]
                if not isinstance(tokens, list) or len(tokens) != 2:
                    continue
                ty, tn = (tokens[1], tokens[0]) if str(outcomes[0]).lower() == "no" else (tokens[0], tokens[1])
                info = {"market_id": mid_, "title": f"{ev.get('title', '')} | {mk.get('groupItemTitle') or mk.get('question') or ''}"[:160],
                        "token_yes": str(ty), "token_no": str(tn),
                        "tick": fnum(mk.get("orderPriceMinTickSize")) or 0.01,
                        "close_ts": parse_ts(mk.get("endDate"))}
                if mid_ in held:
                    kept.append(info)       # bevaka alltid marknader där vi har lager
                    continue
                if excl:
                    continue
                bb, ba = fnum(mk.get("bestBid")), fnum(mk.get("bestAsk"))
                vol = fnum(mk.get("volume24hr")) or 0.0
                if bb is None or ba is None or not (0 < bb < ba < 1):
                    continue
                spread, m = ba - bb, (ba + bb) / 2
                if not (cfg["rt_min_spread"] - 1e-9 <= spread <= cfg["rt_max_spread"]) or not (lo <= m <= hi):
                    continue
                if vol < cfg["rt_min_volume_usd"]:
                    continue
                if info["close_ts"] and not (t_min <= info["close_ts"] <= t_max):
                    continue
                cand.append((vol * min(spread, 0.10), info))
        if len(evs) < 100:
            break
    cand.sort(key=lambda x: -x[0])
    out = kept + [i for _, i in cand[: max(0, cfg["rt_markets"] - len(kept))]]
    log.info("Urval: %d marknader (%d med lager, %d kandidater)", len(out), len(kept), len(cand))
    return out


def settle_closed(http: Http, db: sqlite3.Connection, active_ids: set, now: float) -> None:
    from .polymarket import Polymarket
    pm = Polymarket(http, {"polymarket_default_rate": 0.0})
    rows = db.execute("SELECT market_id, pos, cash FROM rt_positions WHERE settled=0").fetchall()
    for mid, pos, cash in rows:
        if mid in active_ids:
            continue
        if abs(pos) < 1e-9:
            db.execute("UPDATE rt_positions SET settled=1, settle_value=NULL WHERE market_id=?", (mid,))
            continue
        try:
            v = pm.resolution(mid)
        except Exception:  # noqa: BLE001
            v = None
        if v is not None:
            db.execute("UPDATE rt_positions SET settled=1, settle_value=?, mark=?, cash=cash+pos*?, pos=0 "
                       "WHERE market_id=?", (v, v, v, mid))
            db.execute("INSERT INTO rt_events VALUES(?,?,?,?)", (now, "AVGJORD", mid, f"värde {v}, position {pos}"))
    db.commit()


# ------------------------------------------------------------------ körning
async def _run(engine: Engine, minutes: float) -> str:
    import websockets
    end = time.time() + minutes * 60
    note = "ok"
    while time.time() < end:
        try:
            async with websockets.connect(WS_URL, ping_interval=None, max_size=2 ** 24) as ws:
                await ws.send(json.dumps({"assets_ids": engine.tokens(), "type": "market",
                                          "custom_feature_enabled": True}))
                engine.event(time.time(), "ANSLUTEN", None, f"{len(engine.tokens())} tokens")
                last_ping = last_snap = time.time()
                while time.time() < end:
                    now = time.time()
                    if now - last_ping >= 10:
                        await ws.send("PING")
                        last_ping = now
                    if now - last_snap >= 60:
                        engine.snapshot(now)
                        last_snap = now
                    engine.tick(now)
                    try:
                        raw = await asyncio.wait_for(ws.recv(), timeout=1.0)
                    except asyncio.TimeoutError:
                        continue
                    if raw == "PONG":
                        engine.last_msg = time.time()
                        continue
                    data = json.loads(raw)
                    for msg in (data if isinstance(data, list) else [data]):
                        if isinstance(msg, dict):
                            engine.on_message(msg, time.time())
        except Exception as e:  # noqa: BLE001
            note = f"återanslutning efter fel: {e}"
            engine.pull_all(time.time(), "anslutning bruten")
            engine.event(time.time(), "AVBROTT", None, str(e)[:200])
            await asyncio.sleep(3)
    engine.pull_all(time.time(), "körningen slut")
    return note


def run(cfg: dict, minutes: float) -> None:
    db = sqlite3.connect(cfg["rt_db_path"])
    db.executescript(SCHEMA)
    http = Http(cfg["http_timeout_s"], cfg["http_min_interval_s"])
    start = time.time()
    engine = Engine(db, cfg)
    if engine.halted:
        # Inga nya bud, men öppna positioner avräknas fortfarande när marknaderna avgörs
        settle_closed(http, db, set(), start)
        engine.event(start, "STOPPAD", None, "roboten är stoppad efter nedgång; nollställ rt_state.halted manuellt")
        engine.snapshot(time.time())
        db.commit()
        return
    universe = select_universe(http, cfg, db, start)
    settle_closed(http, db, {u["market_id"] for u in universe}, start)
    engine = Engine(db, cfg)     # läs om avräknade belopp
    for u in universe:
        engine.add_market(u)
    db.commit()
    note = asyncio.run(_run(engine, minutes - (time.time() - start) / 60))
    engine.snapshot(time.time())
    db.execute("INSERT INTO rt_runs VALUES(?,?,?,?,?,?,?)",
               (start, time.time(), engine.n_msgs, engine.n_trades, engine.n_fills, len(engine.mkts), note))
    db.commit()
    log.info("Klar: %d meddelanden, %d avslut, %d fyllnader, P&L %.2f $",
             engine.n_msgs, engine.n_trades, engine.n_fills, engine.total_pnl())
