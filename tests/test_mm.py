import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pmscan.common import Event, Market
from pmscan.config import CONFIG
from pmscan.mm import MM, match_fills, quotes_b, quotes_a, _pkg_me, _pkg_ladder, exposure
from pmscan.paper import Store
from pmscan.report import build

NOW = time.time()
CLOSE = NOW + 10 * 86400


def mkt(id, yb, ya, vol=5000, **kw):
    return Market("kalshi", id, id, yb, ya, round(1 - ya, 4), round(1 - yb, 4),
                  close_ts=CLOSE, volume_usd=vol, **kw)


def test_quotes_b_improve_by_tick():
    ev = Event("kalshi", "E", "E", False, [mkt("M", .40, .50)])
    q = quotes_b([(ev, ev.markets[0])], {}, CONFIG, NOW)
    sides = {o["side"]: o["price"] for o in q}
    assert sides == {"buy": .41, "sell": .49}
    assert all(o["size"] == 39 for o in q)        # 20 / max(0.41, 0.51)


def test_quotes_b_filters():
    narrow = mkt("N", .48, .50)
    illiq = mkt("I", .40, .50, vol=10)
    soon = mkt("S", .40, .50); soon.close_ts = NOW + 3600
    ev = Event("kalshi", "E", "E", False, [narrow, illiq, soon])
    assert quotes_b([(ev, m) for m in ev.markets], {}, CONFIG, NOW) == []


def test_quotes_b_inventory_limit():
    ev = Event("kalshi", "E", "E", False, [mkt("M", .40, .50)])
    q = quotes_b([(ev, ev.markets[0])], {"M": {"pos": 200}}, CONFIG, NOW)   # lång 200*0.45 = 90 $ > 60
    assert [o["side"] for o in q] == ["sell"]


def test_pkg_me_and_ladder():
    ev = Event("kalshi", "E", "E", True, [mkt("A", .50, .58), mkt("B", .30, .38), mkt("C", .10, .16)])
    margin, legs = _pkg_me(ev, CONFIG)
    assert abs(margin - (.57 + .37 + .15 - 1)) < 1e-9 and all(l["side"] == "sell" for l in legs)
    a = mkt("GT90", .55, .65, strike_type="greater", floor_strike=90, group="g")
    b = mkt("GT100", .50, .60, strike_type="greater", floor_strike=100, group="g")
    margin, legs = _pkg_ladder(Event("kalshi", "L", "L", False, [a, b]), CONFIG)
    assert abs(margin - (.59 - .56)) < 1e-9


def test_pkg_me_skips_dead_books():
    dead = [mkt(f"D{i}", .01, .99) for i in range(5)]
    ev = Event("kalshi", "E", "E", True, [mkt("A", .55, .60), mkt("B", .48, .52)] + dead)
    margin, legs = _pkg_me(ev, CONFIG)
    assert {l["market"].id for l in legs} == {"A", "B"} and abs(margin - (.59 + .51 - 1)) < 1e-9


def test_match_fills():
    orders = [{"market_id": "M", "side": "buy", "price": .41, "size": 10, "placed_ts": 100},
              {"market_id": "M", "side": "sell", "price": .49, "size": 10, "placed_ts": 100}]
    trades = [{"market_id": "M", "ts": 90, "price": .30, "qty": 50, "taker_buys_yes": False},   # före budet
              {"market_id": "M", "ts": 110, "price": .42, "qty": 50, "taker_buys_yes": False},  # för högt
              {"market_id": "M", "ts": 120, "price": .40, "qty": 6, "taker_buys_yes": False},
              {"market_id": "M", "ts": 130, "price": .41, "qty": 9, "taker_buys_yes": False},
              {"market_id": "M", "ts": 140, "price": .50, "qty": 3, "taker_buys_yes": True}]
    f = match_fills(orders, trades)
    assert [(o["side"], q) for o, t, q in f] == [("buy", 6), ("buy", 4), ("sell", 3)]


class FakeClient:
    def __init__(self):
        self.trade_list, self.res = [], {}
    def trades(self, markets, since):
        ids = {m.id for m in markets}
        return [t for t in self.trade_list if t["market_id"] in ids and t["ts"] > since]
    def resolution(self, mid):
        return self.res.get(mid)
    def maker_rate(self, series=None):
        return 0.0


def test_mm_step_end_to_end(tmp_path):
    cfg = dict(CONFIG)
    store = Store(str(tmp_path / "m.sqlite"))
    mm, c = MM(store, cfg), FakeClient()
    ev = Event("kalshi", "E", "Event", False, [mkt("M", .40, .50)])
    mm.step("kalshi", c, [ev])                               # lägger bud 0.41 / 0.49
    t0 = store.db.execute("SELECT MAX(placed_ts) FROM mm_orders").fetchone()[0]
    c.trade_list = [{"market_id": "M", "ts": t0 + 0.001, "price": .40, "qty": 39, "taker_buys_yes": False},
                    {"market_id": "M", "ts": t0 + 0.002, "price": .50, "qty": 20, "taker_buys_yes": True}]
    time.sleep(0.05)
    mm.step("kalshi", c, [ev])                               # köper 39 @ .41, säljer 20 @ .49
    pos = store.db.execute("SELECT pos, cash FROM mm_positions WHERE strategy='B' AND market_id='M'").fetchone()
    assert pos["pos"] == 19 and abs(pos["cash"] - (-39 * .41 + 20 * .49)) < 1e-9
    pnl, expo, n = mm.pnl("B", "kalshi")
    assert abs(pnl - (-39 * .41 + 20 * .49 + 19 * .45)) < 1e-9 and n == 1
    edge = store.db.execute("SELECT SUM(edge) FROM mm_fills").fetchone()[0]
    assert abs(edge - (39 * .04 + 20 * .04)) < 1e-9
    # marknaden försvinner och avgörs som JA
    c.res = {"M": 1.0}
    mm.step("kalshi", c, [Event("kalshi", "X", "X", False, [mkt("Z", .10, .12, vol=0)])])
    r = store.db.execute("SELECT * FROM mm_positions WHERE strategy='B' AND market_id='M'").fetchone()
    assert r["settled"] == 1 and r["pos"] == 0 and abs(r["cash"] - (-39 * .41 + 20 * .49 + 19)) < 1e-9
    store.add_scan("kalshi", 1, 1, 0, 0, 0)
    txt = build(store)
    assert "MARKET MAKING" in txt
    print(txt)
