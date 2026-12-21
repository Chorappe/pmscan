import os, sqlite3, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pmscan.config import CONFIG
from pmscan.rt import Engine, round_tick, _excluded

T0 = 1_800_000_000.0


def eng(**over):
    cfg = dict(CONFIG, **over)
    e = Engine(sqlite3.connect(":memory:"), cfg)
    e.add_market({"market_id": "M", "title": "Test", "token_yes": "Y", "token_no": "N", "tick": 0.01, "close_ts": None})
    return e


def book(bb, ba, t=T0):
    return {"event_type": "book", "asset_id": "Y", "bids": [{"price": str(bb), "size": "100"}],
            "asks": [{"price": str(ba), "size": "100"}]}


def trade(price, size, side, asset="Y", tx=None):
    return {"event_type": "last_trade_price", "asset_id": asset, "price": str(price), "size": str(size),
            "side": side, "transaction_hash": tx}


def test_round_tick():
    assert round_tick(0.414, 0.01, True) == 0.41 and round_tick(0.411, 0.01, False) == 0.42


def test_quotes_one_tick_inside():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    q = e.mkts["M"].quotes
    assert q["buy"].price == 0.41 and q["sell"].price == 0.49 and q["buy"].improved
    assert q["buy"].size == 24          # 10 $ / 0.41
    assert q["sell"].size == 19         # 10 $ / (1-0.49)


def test_no_quotes_when_spread_narrow():
    e = eng()
    e.on_message(book(0.48, 0.50), T0)
    assert e.mkts["M"].quotes == {}


def test_fill_needs_latency_and_direction():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    e.on_message(trade(0.40, 5, "SELL"), T0 + 0.5)       # före fördröjningen -> ingen fyllnad
    assert e.n_fills == 0
    e.on_message(trade(0.50, 5, "BUY"), T0 + 2)          # taker köper vid utbudet -> vårt säljbud 0.49
    m = e.mkts["M"]
    assert e.n_fills == 1 and m.pos == -5 and abs(m.cash - 5 * 0.49) < 1e-9
    e.on_message(trade(0.40, 30, "SELL"), T0 + 3)        # taker säljer till 0.40 -> vårt köpbud 0.41 (24 st)
    assert m.pos == -5 + 24


def test_joined_quote_needs_price_through():
    e = eng()
    m = e.mkts["M"]
    m.pos = 40                                          # lutning gör köpbudet 0.39 = under bästa bud (ej förbättrat)
    e.on_message(book(0.40, 0.50), T0)
    e.on_message(trade(0.39, 5, "SELL"), T0 + 2)        # avslut exakt på vårt pris räcker inte
    assert m.pos == 40
    e.on_message(trade(0.38, 5, "SELL"), T0 + 3)
    assert m.pos == 45


def test_no_token_trade_is_mirrored():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    # köp av NEJ till 0.60 = sälj av JA till 0.40 -> fyller vårt köpbud 0.41
    e.on_message(trade(0.60, 7, "BUY", asset="N"), T0 + 2)
    assert e.mkts["M"].pos == 7


def test_same_tx_counted_once():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    e.on_message(trade(0.40, 7, "SELL", asset="Y", tx="0xabc"), T0 + 2)
    e.on_message(trade(0.60, 7, "BUY", asset="N", tx="0xabc"), T0 + 2)
    assert e.mkts["M"].pos == 7


def test_skew_moves_quotes_down_when_long():
    e = eng()
    m = e.mkts["M"]
    m.pos = 40                                          # 40 * 0.45 = 18 $ lång
    e.on_message(book(0.40, 0.50), T0)
    assert m.quotes["sell"].price == 0.48              # 0.49 - 0.018 = 0.472, avrundat uppåt
    assert m.quotes["buy"].price == 0.39 and not m.quotes["buy"].improved


def test_position_limit_blocks_increasing_side():
    e = eng()
    m = e.mkts["M"]
    m.pos = 50                                          # 22.5 $ + 10 > 30
    e.on_message(book(0.40, 0.50), T0)
    assert "buy" not in m.quotes and "sell" in m.quotes


def test_fast_move_pulls_quotes():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    e.on_message(book(0.45, 0.55), T0 + 5)             # mitt 0.45 -> 0.50 på 5 s
    m = e.mkts["M"]
    assert m.quotes == {} and m.pulled_until == T0 + 5 + 60
    e.last_msg = T0 + 65
    e.tick(T0 + 66)
    assert m.quotes                                    # tillbaka efter pausen


def test_daily_loss_pause_and_drawdown_halt():
    e = eng()
    e.check_risk(T0)
    m = e.mkts["M"]
    e.on_message(book(0.40, 0.50), T0)
    m.cash -= 25                                       # tappa 25 $ samma dag
    e.check_risk(T0 + 10)
    assert not e.trading_allowed()
    e.on_message(book(0.40, 0.50), T0 + 11)
    assert m.quotes == {}
    e.check_risk(T0 + 86400)                           # nytt dygn -> får handla igen
    assert e.trading_allowed()
    m.cash -= 90                                       # totalt 115 $ under toppen 0
    e.check_risk(T0 + 86400 + 5)
    assert e.halted and not e.trading_allowed()


def test_stale_feed_pulls_all():
    e = eng()
    e.on_message(book(0.40, 0.50), T0)
    e.tick(T0 + 30)
    assert e.mkts["M"].quotes == {}


def test_excluded_tags():
    assert _excluded({"title": "Fed decision", "tags": [{"slug": "politics"}]}, CONFIG)
    assert not _excluded({"title": "GPT-6 released by June?", "tags": [{"slug": "ai"}]}, CONFIG)
