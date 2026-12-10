"""Market making-simulering på papper.

Varje körning:
  1. Fyll förra körningens virtuella bud mot RIKTIGA avslut som skett sedan dess.
     Ett köpbud på JA till pris P fylls av avslut där en taker sålde JA till <= P
     (och omvänt för säljbud). Vi lägger oss alltid ett prissteg innanför bästa
     bud/utbud, så vi hade stått först i kön till det priset.
  2. Avräkna positioner i marknader som avgjorts, värdera övriga till mittpris.
  3. Lägg nya virtuella bud (de lever till nästa körning, ungefär en timme).

B  Spreadhandel: köp- och säljbud i marknader med bred spread och omsättning.
A  Inkonsekvenser via bud: paket av bud som ger garanterad vinst OM alla ben fylls.
   - ME: sälj JA (= köp NEJ) på alla utfall i ett event där högst ett kan bli JA.
   - Trappa: köp JA på lägre tröskel, sälj JA på högre tröskel (samma underliggande).

Allt räknas i JA-kontrakt: positiv position = lång JA, negativ = lång NEJ.
"""
from __future__ import annotations

import logging
import math
import time
from typing import Optional

from .common import Event, Market

log = logging.getLogger("pmscan.mm")

SCHEMA = """
CREATE TABLE IF NOT EXISTS mm_orders(
  id INTEGER PRIMARY KEY, placed_ts REAL, strategy TEXT, venue TEXT, market_id TEXT,
  event_id TEXT, title TEXT, side TEXT, price REAL, size REAL, filled REAL DEFAULT 0,
  mid REAL, group_id TEXT, maker_rate REAL, status TEXT DEFAULT 'live', cond TEXT, token TEXT);
CREATE INDEX IF NOT EXISTS ix_mmo ON mm_orders(venue, status);
CREATE TABLE IF NOT EXISTS mm_fills(
  id INTEGER PRIMARY KEY, order_id INTEGER, ts REAL, strategy TEXT, venue TEXT,
  market_id TEXT, side TEXT, price REAL, qty REAL, fee REAL, edge REAL, group_id TEXT);
CREATE TABLE IF NOT EXISTS mm_positions(
  strategy TEXT, venue TEXT, market_id TEXT, title TEXT, pos REAL DEFAULT 0,
  cash REAL DEFAULT 0, fees REAL DEFAULT 0, mark REAL, close_ts REAL,
  settled INTEGER DEFAULT 0, settle_value REAL, updated_ts REAL,
  PRIMARY KEY(strategy, venue, market_id));
CREATE TABLE IF NOT EXISTS mm_snapshots(
  ts REAL, strategy TEXT, venue TEXT, pnl REAL, exposure REAL, open_positions INTEGER);
CREATE TABLE IF NOT EXISTS mm_state(venue TEXT PRIMARY KEY, last_run REAL);
"""


def maker_fee(price: float, qty: float, rate: float) -> float:
    if rate <= 0:
        return 0.0
    return math.ceil(rate * qty * price * (1 - price) * 100 - 1e-9) / 100


def _mid(m: Market) -> Optional[float]:
    if m.yes_bid is None or m.yes_ask is None:
        return None
    return (m.yes_bid + m.yes_ask) / 2


def exposure(pos: float, mark: float) -> float:
    """Kapital som står på spel i en position (det man kan förlora)."""
    return pos * mark if pos > 0 else -pos * (1 - mark)


# ---------------------------------------------------------------- orderförslag
def quotes_b(markets: list[tuple[Event, Market]], positions: dict, cfg: dict, now: float) -> list[dict]:
    lo, hi = cfg["mm_b_mid_range"]
    t_min = now + cfg["mm_min_days_to_close"] * 86400
    t_max = now + cfg["mm_max_days_to_close"] * 86400
    cand = []
    for ev, m in markets:
        mid = _mid(m)
        if mid is None or not (lo <= mid <= hi):
            continue
        spread = m.yes_ask - m.yes_bid
        held = abs(positions.get(m.id, {}).get("pos", 0)) > 0
        if not (cfg["mm_b_min_spread"] - 1e-9 <= spread <= cfg["mm_b_max_spread"]):
            continue
        if spread < 3 * m.tick - 1e-9:
            continue
        if m.close_ts and not (t_min <= m.close_ts <= t_max):
            continue
        if m.volume_usd < cfg["mm_b_min_volume_usd"] and not held:
            continue
        score = m.volume_usd * min(spread, 0.10) + (1e12 if held else 0)
        cand.append((score, ev, m, mid))
    cand.sort(key=lambda x: -x[0])
    out = []
    for _, ev, m, mid in cand[: cfg["mm_b_markets_per_venue"]]:
        bid = round(m.yes_bid + m.tick, 6)
        ask = round(m.yes_ask - m.tick, 6)
        qty = math.floor(cfg["mm_quote_usd"] / max(bid, 1 - ask))
        if qty < 1:
            continue
        pos = positions.get(m.id, {}).get("pos", 0)
        base = dict(strategy="B", venue=m.venue, market_id=m.id, event_id=ev.id,
                    title=f"{ev.title} | {m.title}"[:160], mid=mid, group_id=None,
                    close_ts=m.close_ts)
        if exposure(pos, mid) < cfg["mm_max_inventory_usd"] or pos < 0:
            out.append(dict(base, side="buy", price=bid, size=qty))
        if exposure(pos, mid) < cfg["mm_max_inventory_usd"] or pos > 0:
            out.append(dict(base, side="sell", price=ask, size=qty))
    return out


def _live_book(m: Market, cfg: dict) -> bool:
    return (m.yes_bid is not None and m.yes_ask is not None
            and m.yes_ask - m.yes_bid <= cfg["mm_a_max_leg_spread"] + 1e-9)


def _pkg_me(ev: Event, cfg: dict) -> Optional[tuple[float, list[dict]]]:
    legs = []
    for m in ev.markets:
        if not _live_book(m, cfg):
            continue
        p = round(m.yes_ask - m.tick, 6)           # vi säljer JA här (= köper NEJ till 1-p)
        if p <= (m.yes_bid or 0) + 1e-9 or p <= m.tick:
            continue
        legs.append((m, p))
    if len(legs) < 2:
        return None
    legs.sort(key=lambda x: -x[1])                  # dyraste JA först = störst bidrag
    legs = legs[: cfg["mm_a_max_legs"]]
    margin = sum(p for _, p in legs) - 1            # vinst per paket om alla fylls (före avgift)
    if margin < cfg["mm_a_min_margin"]:
        return None
    collat = sum(1 - p for _, p in legs)
    qty = math.floor(cfg["mm_a_package_usd"] / collat)
    if qty < 1:
        return None
    return margin, [dict(market=m, side="sell", price=p, size=qty) for m, p in legs]


def _pkg_ladder(ev: Event, cfg: dict) -> Optional[tuple[float, list[dict]]]:
    groups: dict = {}
    for m in ev.markets:
        if m.strike_type in ("greater", "greater_or_equal") and m.floor_strike is not None \
                and _live_book(m, cfg):
            groups.setdefault(("up", m.group), []).append(m)
    best = None
    for (_, _g), ms in groups.items():
        ms.sort(key=lambda m: m.floor_strike)
        for i, a in enumerate(ms):
            for b in ms[i + 1:]:
                if b.floor_strike <= a.floor_strike or a.yes_bid is None or b.yes_ask is None:
                    continue
                pa = round(a.yes_bid + a.tick, 6)    # köp JA på lägre tröskel
                pb = round(b.yes_ask - b.tick, 6)    # sälj JA på högre tröskel
                if a.yes_ask is not None and pa >= a.yes_ask - 1e-9:
                    continue
                if b.yes_bid is not None and pb <= b.yes_bid + 1e-9:
                    continue
                margin = pb - pa                      # betalar minst 1, kostar pa + (1-pb)
                if margin >= cfg["mm_a_min_margin"] and (best is None or margin > best[0]):
                    qty = math.floor(cfg["mm_a_package_usd"] / (pa + 1 - pb))
                    if qty >= 1:
                        best = (margin, [dict(market=a, side="buy", price=pa, size=qty),
                                         dict(market=b, side="sell", price=pb, size=qty)])
    return best


def quotes_a(events: list[Event], cfg: dict, now: float, run_id: int) -> list[dict]:
    t_min = now + cfg["mm_min_days_to_close"] * 86400
    t_max = now + cfg["mm_max_days_to_close"] * 86400
    cand = []
    for ev in events:
        ts = [m.close_ts for m in ev.markets if m.close_ts]
        if ts and not (t_min <= max(ts) <= t_max):
            continue
        pkg = _pkg_me(ev, cfg) if ev.mutually_exclusive else _pkg_ladder(ev, cfg)
        if pkg:
            cand.append((pkg[0], ev, pkg[1]))
    cand.sort(key=lambda x: -x[0])
    out = []
    for margin, ev, legs in cand[: cfg["mm_a_packages_per_venue"]]:
        kind = "ME" if ev.mutually_exclusive else "TRAPPA"
        gid = f"{ev.venue}|{ev.id}|{kind}|{run_id}|{len(legs)}|{margin:.4f}"
        for l in legs:
            m = l["market"]
            out.append(dict(strategy="A", venue=m.venue, market_id=m.id, event_id=ev.id,
                            title=f"{ev.title} | {m.title}"[:160], side=l["side"],
                            price=l["price"], size=l["size"], mid=_mid(m), group_id=gid,
                            close_ts=m.close_ts))
    return out


# ---------------------------------------------------------------- fyllnad
def match_fills(orders: list[dict], trades: list[dict]) -> list[tuple[dict, dict, float]]:
    """Returnerar (order, trade, qty). Ett avslut kan fylla flera av våra bud i följd."""
    fills = []
    by_mkt: dict = {}
    for t in sorted(trades, key=lambda t: t["ts"]):
        by_mkt.setdefault(t["market_id"], []).append(t)
    for o in orders:
        rem = o["size"] - o.get("filled", 0)
        for t in by_mkt.get(o["market_id"], []):
            if rem <= 1e-9:
                break
            if t["ts"] <= o["placed_ts"]:
                continue
            hit = (o["side"] == "buy" and not t["taker_buys_yes"] and t["price"] <= o["price"] + 1e-9) or \
                  (o["side"] == "sell" and t["taker_buys_yes"] and t["price"] >= o["price"] - 1e-9)
            if hit:
                q = min(rem, t["qty"])
                fills.append((o, t, q))
                rem -= q
    return fills


# ---------------------------------------------------------------- huvudsteg
class MM:
    def __init__(self, store, cfg: dict):
        self.db = store.db
        self.db.executescript(SCHEMA)
        self.cfg = cfg

    def _positions(self, strategy: str, venue: str) -> dict:
        rows = self.db.execute("SELECT * FROM mm_positions WHERE strategy=? AND venue=? AND settled=0",
                               (strategy, venue)).fetchall()
        return {r["market_id"]: dict(r) for r in rows}

    def _apply_fill(self, o: dict, ts: float, qty: float):
        fee = maker_fee(o["price"], qty, o["maker_rate"] or 0.0)
        sign = 1 if o["side"] == "buy" else -1
        edge = ((o["mid"] - o["price"]) if sign == 1 else (o["price"] - o["mid"])) if o["mid"] is not None else 0.0
        self.db.execute(
            "INSERT INTO mm_fills(order_id,ts,strategy,venue,market_id,side,price,qty,fee,edge,group_id)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
            (o["id"], ts, o["strategy"], o["venue"], o["market_id"], o["side"], o["price"], qty, fee,
             edge * qty, o["group_id"]))
        self.db.execute("UPDATE mm_orders SET filled=filled+? WHERE id=?", (qty, o["id"]))
        self.db.execute(
            "INSERT INTO mm_positions(strategy,venue,market_id,title,pos,cash,fees,mark,close_ts,updated_ts)"
            " VALUES(?,?,?,?,0,0,0,?,?,?) ON CONFLICT(strategy,venue,market_id) DO NOTHING",
            (o["strategy"], o["venue"], o["market_id"], o["title"], o["mid"], o.get("close_ts"), ts))
        self.db.execute(
            "UPDATE mm_positions SET pos=pos+?, cash=cash-?, fees=fees+?, updated_ts=? "
            "WHERE strategy=? AND venue=? AND market_id=?",
            (sign * qty, sign * qty * o["price"], fee, ts, o["strategy"], o["venue"], o["market_id"]))

    def step(self, venue: str, client, events: list[Event]) -> None:
        now = time.time()
        live_markets = {m.id: (ev, m) for ev in events for m in ev.markets}

        # 1. fyll förra körningens bud
        orders = [dict(r) for r in self.db.execute(
            "SELECT o.*, p.close_ts FROM mm_orders o LEFT JOIN mm_positions p "
            "ON p.strategy=o.strategy AND p.venue=o.venue AND p.market_id=o.market_id "
            "WHERE o.venue=? AND o.status='live'", (venue,)).fetchall()]
        n_fills = 0
        if orders:
            mkts, seen = [], set()
            for o in orders:
                if o["market_id"] in seen:
                    continue
                seen.add(o["market_id"])
                if o["market_id"] in live_markets:
                    mkts.append(live_markets[o["market_id"]][1])
                else:   # marknaden kan ha stängt sedan dess; hämta avslut ändå
                    mkts.append(Market(venue, o["market_id"], "", None, None, None, None,
                                       condition_id=o["cond"], token_yes=o["token"]))
            since = min(o["placed_ts"] for o in orders)
            try:
                trades = client.trades(mkts, since)
            except Exception as e:  # noqa: BLE001
                log.warning("%s: kunde inte hämta avslut: %s", venue, e)
                trades = None
            if trades is not None:
                for o, t, q in match_fills(orders, trades):
                    self._apply_fill(o, t["ts"], q)
                    n_fills += 1
                self.db.execute("UPDATE mm_orders SET status='done' WHERE venue=? AND status='live'", (venue,))

        # 2. avräkna / värdera positioner
        for r in self.db.execute("SELECT * FROM mm_positions WHERE venue=? AND settled=0", (venue,)).fetchall():
            r = dict(r)
            if r["market_id"] not in live_markets and abs(r["pos"]) < 1e-9:
                self.db.execute("UPDATE mm_positions SET settled=1 WHERE strategy=? AND venue=? AND market_id=?",
                                (r["strategy"], venue, r["market_id"]))
                continue
            if r["market_id"] in live_markets:
                mid = _mid(live_markets[r["market_id"]][1])
                if mid is not None:
                    self.db.execute("UPDATE mm_positions SET mark=? WHERE strategy=? AND venue=? AND market_id=?",
                                    (mid, r["strategy"], venue, r["market_id"]))
                continue
            try:
                v = client.resolution(r["market_id"])
            except Exception:  # noqa: BLE001
                v = None
            if v is not None:
                self.db.execute(
                    "UPDATE mm_positions SET settled=1, settle_value=?, mark=?, cash=cash+pos*?, pos=0 "
                    "WHERE strategy=? AND venue=? AND market_id=?",
                    (v, v, v, r["strategy"], venue, r["market_id"]))

        # 3. nya bud
        run_id = int(now)
        pos_b = self._positions("B", venue)
        new = quotes_b(list(live_markets.values()), pos_b, self.cfg, now) + quotes_a(events, self.cfg, now, run_id)
        for o in new:
            m = live_markets[o["market_id"]][1]
            rate = client.maker_rate(m.series) if venue == "kalshi" else client.maker_rate()
            self.db.execute(
                "INSERT INTO mm_orders(placed_ts,strategy,venue,market_id,event_id,title,side,price,size,mid,"
                "group_id,maker_rate,cond,token) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (now, o["strategy"], venue, o["market_id"], o["event_id"], o["title"], o["side"], o["price"],
                 o["size"], o["mid"], o["group_id"], rate, m.condition_id, m.token_yes))
            self.db.execute(
                "INSERT INTO mm_positions(strategy,venue,market_id,title,mark,close_ts,updated_ts)"
                " VALUES(?,?,?,?,?,?,?) ON CONFLICT(strategy,venue,market_id) DO UPDATE SET close_ts=excluded.close_ts",
                (o["strategy"], venue, o["market_id"], o["title"], o["mid"], o["close_ts"], now))

        # 4. ögonblicksbild
        for strat in ("A", "B"):
            pnl, expo, n = self.pnl(strat, venue)
            self.db.execute("INSERT INTO mm_snapshots VALUES(?,?,?,?,?,?)", (now, strat, venue, pnl, expo, n))
        self.db.commit()
        log.info("%s MM: %d fyllnader, %d nya bud (A %d, B %d)", venue, n_fills, len(new),
                 sum(o["strategy"] == "A" for o in new), sum(o["strategy"] == "B" for o in new))

    def pnl(self, strategy: str, venue: str) -> tuple[float, float, int]:
        rows = self.db.execute("SELECT * FROM mm_positions WHERE strategy=? AND venue=?",
                               (strategy, venue)).fetchall()
        pnl = expo = 0.0
        n = 0
        for r in rows:
            mark = r["mark"] if r["mark"] is not None else 0.5
            pnl += r["cash"] + r["pos"] * mark - r["fees"]
            if not r["settled"] and abs(r["pos"]) > 1e-9:
                expo += exposure(r["pos"], mark)
                n += 1
        return pnl, expo, n
