"""SQLite-lagring: skanningar, observationer (sightings) och pappersaffärer."""
from __future__ import annotations

import json
import sqlite3
import time
from dataclasses import asdict
from typing import Optional

from .strategies import Opportunity

SCHEMA = """
CREATE TABLE IF NOT EXISTS scans(
  id INTEGER PRIMARY KEY, ts REAL, venue TEXT, events INTEGER, markets INTEGER,
  candidates INTEGER, confirmed INTEGER, duration_s REAL, error TEXT);
CREATE TABLE IF NOT EXISTS sightings(
  id INTEGER PRIMARY KEY, scan_id INTEGER, ts REAL, key TEXT, strategy TEXT, venue TEXT,
  event_id TEXT, event_title TEXT, n_legs INTEGER, qty INTEGER, cost REAL, fees REAL,
  profit_worst REAL, profit_assumed REAL, roi_assumed REAL,
  profit_slip1c REAL, close_ts REAL, flags TEXT);
CREATE INDEX IF NOT EXISTS ix_sight_key ON sightings(key);
CREATE TABLE IF NOT EXISTS trades(
  id INTEGER PRIMARY KEY, key TEXT, opened_ts REAL, strategy TEXT, venue TEXT,
  event_id TEXT, event_title TEXT, url TEXT, qty INTEGER, cost REAL, fees REAL,
  payout_worst REAL, payout_assumed REAL, expected_profit REAL, flags TEXT,
  close_ts REAL, legs_json TEXT, status TEXT DEFAULT 'open',
  payout_actual REAL, pnl REAL, settled_ts REAL);
CREATE INDEX IF NOT EXISTS ix_trades_status ON trades(status);
"""


class Store:
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)

    # ---------- skanningar ----------
    def add_scan(self, venue, events, markets, candidates, confirmed, duration, error=None) -> int:
        cur = self.db.execute(
            "INSERT INTO scans(ts,venue,events,markets,candidates,confirmed,duration_s,error)"
            " VALUES(?,?,?,?,?,?,?,?)",
            (time.time(), venue, events, markets, candidates, confirmed, duration, error))
        self.db.commit()
        return cur.lastrowid

    def add_sighting(self, scan_id: int, opp: Opportunity, ev: dict, slip: dict):
        self.db.execute(
            "INSERT INTO sightings(scan_id,ts,key,strategy,venue,event_id,event_title,n_legs,qty,"
            "cost,fees,profit_worst,profit_assumed,roi_assumed,profit_slip1c,close_ts,flags)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (scan_id, time.time(), opp.key, opp.strategy, opp.venue, opp.event_id,
             opp.event_title, len(opp.legs), ev["qty"], ev["cost"], ev["fees"],
             ev["profit_worst"], ev["profit_assumed"], ev["roi_assumed"],
             slip["profit_assumed"], opp.close_ts, ",".join(opp.flags)))
        self.db.commit()

    # ---------- pappershandel ----------
    def open_exposure(self, venue: str, strategy: str) -> float:
        r = self.db.execute("SELECT COALESCE(SUM(cost),0) FROM trades WHERE status='open'"
                            " AND venue=? AND strategy=?", (venue, strategy)).fetchone()
        return r[0]

    def has_open(self, opp: Opportunity) -> bool:
        r = self.db.execute(
            "SELECT 1 FROM trades WHERE status='open' AND venue=? AND event_id=? AND strategy=?",
            (opp.venue, opp.event_id, opp.strategy)).fetchone()
        return r is not None

    def open_trade(self, opp: Opportunity, ev: dict) -> int:
        cur = self.db.execute(
            "INSERT INTO trades(key,opened_ts,strategy,venue,event_id,event_title,url,qty,cost,fees,"
            "payout_worst,payout_assumed,expected_profit,flags,close_ts,legs_json)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (opp.key, time.time(), opp.strategy, opp.venue, opp.event_id, opp.event_title,
             opp.url, ev["qty"], ev["cost"], ev["fees"], opp.payout_worst, opp.payout_assumed,
             ev["profit_assumed"], ",".join(opp.flags), opp.close_ts,
             json.dumps([asdict(l) for l in opp.legs])))
        self.db.commit()
        return cur.lastrowid

    def open_trades(self) -> list[sqlite3.Row]:
        return self.db.execute("SELECT * FROM trades WHERE status='open'").fetchall()

    def settle(self, trade_id: int, payout: float):
        row = self.db.execute("SELECT cost FROM trades WHERE id=?", (trade_id,)).fetchone()
        self.db.execute(
            "UPDATE trades SET status='settled', payout_actual=?, pnl=?, settled_ts=? WHERE id=?",
            (payout, payout - row["cost"], time.time(), trade_id))
        self.db.commit()


def settle_payout(legs: list[dict], qty: int, yes_values: dict[str, Optional[float]]) -> Optional[float]:
    """Total utbetalning om alla ben är avgjorda, annars None."""
    total = 0.0
    for l in legs:
        v = yes_values.get(l["market_id"])
        if v is None:
            return None
        total += qty * (v if l["side"] == "yes" else 1 - v)
    return total
