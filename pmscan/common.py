from __future__ import annotations

import json
import logging
import math
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional

import requests

log = logging.getLogger("pmscan")


@dataclass
class Market:
    venue: str
    id: str                      # Kalshi: ticker. Polymarket: market id
    title: str
    yes_bid: Optional[float]
    yes_ask: Optional[float]
    no_bid: Optional[float]
    no_ask: Optional[float]
    yes_ask_size: Optional[float] = None
    no_ask_size: Optional[float] = None
    close_ts: Optional[float] = None
    strike_type: Optional[str] = None
    floor_strike: Optional[float] = None
    cap_strike: Optional[float] = None
    fee_rate: float = 0.0        # taker-koefficient i fee = rate * C * p * (1-p)
    fee_round_cent: bool = False # Kalshi avrundar avgiften uppåt till hel cent
    token_yes: Optional[str] = None
    token_no: Optional[str] = None
    group: Optional[str] = None  # vilken underliggande en tröskelmarknad gäller (lag, spelare ...)
    volume_usd: float = 0.0      # ungefärlig omsättning senaste 24 h i dollar
    tick: float = 0.01           # minsta prissteg
    condition_id: Optional[str] = None  # Polymarket: nyckel för avslutshistorik
    series: Optional[str] = None # Kalshi: serie (för avgiftsuppslag)


@dataclass
class Event:
    venue: str
    id: str
    title: str
    mutually_exclusive: bool
    markets: list[Market] = field(default_factory=list)
    url: str = ""
    series: Optional[str] = None
    exhaustive_verified: bool = False   # vi kan sällan verifiera detta automatiskt


def taker_fee(price: float, qty: float, rate: float, round_cent: bool) -> float:
    f = rate * qty * price * (1.0 - price)
    if round_cent:
        f = math.ceil(f * 100 - 1e-9) / 100
    return max(f, 0.0)


def fnum(v: Any) -> Optional[float]:
    if v is None or v == "":
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def clean_bid(v: Optional[float]) -> Optional[float]:
    return v if v is not None and 0 < v < 1 else None


def clean_ask(v: Optional[float]) -> Optional[float]:
    return v if v is not None and 0 < v < 1 else None


def parse_ts(v: Any) -> Optional[float]:
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.timestamp()
    except ValueError:
        return None


def maybe_json(v: Any) -> Any:
    if isinstance(v, str):
        try:
            return json.loads(v)
        except ValueError:
            return v
    return v


def dig(d: Any, *paths: str, default=None):
    """Hämta första fält som finns, t.ex. dig(m, 'bestBid', 'trading.bestBid')."""
    for p in paths:
        cur = d
        ok = True
        for part in p.split("."):
            if isinstance(cur, dict) and part in cur:
                cur = cur[part]
            else:
                ok = False
                break
        if ok and cur is not None:
            return cur
    return default


class Http:
    def __init__(self, timeout: float = 20, min_interval: float = 0.12):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "pmscan/0.1 (read-only research)"
        self.timeout = timeout
        self.min_interval = min_interval
        self._last = 0.0

    def get_json(self, url: str, params: dict | None = None, retries: int = 4):
        for attempt in range(retries):
            wait = self.min_interval - (time.time() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.time()
            try:
                r = self.s.get(url, params=params, timeout=self.timeout)
                if r.status_code == 429 or r.status_code >= 500:
                    raise requests.HTTPError(f"HTTP {r.status_code}", response=r)
                r.raise_for_status()
                return r.json()
            except (requests.RequestException, ValueError) as e:
                status = getattr(getattr(e, "response", None), "status_code", None)
                if status is not None and 400 <= status < 500 and status != 429:
                    raise
                if attempt == retries - 1:
                    raise
                back = 2 ** attempt
                log.warning("Fel mot %s (%s), försöker igen om %ss", url, e, back)
                time.sleep(back)
