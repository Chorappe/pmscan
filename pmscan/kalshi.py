"""Kalshi: publika endpoints, ingen inloggning krävs för att läsa marknadsdata."""
from __future__ import annotations

import json
import logging
import re
from typing import Optional

from .common import Event, Http, Market, clean_ask, clean_bid, fnum, parse_ts

log = logging.getLogger("pmscan.kalshi")

BASE = "https://api.elections.kalshi.com/trade-api/v2"
VENUE = "kalshi"


def _px(m: dict, key: str) -> Optional[float]:
    v = fnum(m.get(f"{key}_dollars"))
    if v is not None:
        return v
    v = fnum(m.get(key))              # äldre fält i cent
    return v / 100 if v is not None else None


def _group(m: dict) -> str:
    """Identifiera underliggande. Kalshi lägger lag/spelare i custom_strike; annars
    används undertiteln utan siffror, t.ex. 'Blake Corum: #+'."""
    cs = m.get("custom_strike")
    if cs:
        return json.dumps(cs, sort_keys=True)
    t = m.get("yes_sub_title") or m.get("subtitle") or ""
    return re.sub(r"[-+]?\d[\d,.]*", "#", t).strip()


def _size(m: dict, key: str) -> Optional[float]:
    v = fnum(m.get(f"{key}_fp"))
    return v if v is not None else fnum(m.get(key))


class Kalshi:
    def __init__(self, http: Http, cfg: dict):
        self.http = http
        self.cfg = cfg
        self._fee_mult: dict[str, float] = {}
        self._fee_type: dict[str, str] = {}

    # ---------- avgifter ----------
    def fee_rate(self, series: Optional[str]) -> float:
        base = self.cfg["kalshi_taker_rate"]
        if not series:
            return base
        if series not in self._fee_mult:
            mult = 1.0
            try:
                d = self.http.get_json(f"{BASE}/series/{series}")
                s = d.get("series", d)
                mult = fnum(s.get("fee_multiplier")) or 1.0
                self._fee_type[series] = str(s.get("fee_type", "")).lower()
                if str(s.get("fee_type", "")).lower() in ("free", "none", "no_fee"):
                    mult = 0.0
            except Exception as e:  # noqa: BLE001
                log.debug("Kunde inte läsa serie %s: %s", series, e)
            self._fee_mult[series] = mult
        return base * self._fee_mult[series]

    def maker_rate(self, series: Optional[str]) -> float:
        """Kalshi tar maker-avgift bara i serier med fee_type som innehåller 'maker'."""
        self.fee_rate(series)  # fyller cache för multiplikator
        ft = self._fee_type.get(series or "", "")
        if "maker" not in ft:
            return 0.0
        return self.cfg["kalshi_maker_rate"] * self._fee_mult.get(series or "", 1.0)

    def trades(self, markets: list, since: float) -> list[dict]:
        """Avslut sedan `since`, normaliserade: market_id, ts, price (JA-pris), qty, taker_buys_yes."""
        out = []
        for m in markets:
            cursor = None
            for _ in range(10):
                params = {"ticker": m.id, "min_ts": int(since), "limit": 1000}
                if cursor:
                    params["cursor"] = cursor
                d = self.http.get_json(f"{BASE}/markets/trades", params)
                for t in d.get("trades", []):
                    side = t.get("taker_outcome_side") or t.get("taker_side")
                    price = _px(t, "yes_price")
                    qty = _size(t, "count")
                    ts = parse_ts(t.get("created_time"))
                    if side not in ("yes", "no") or price is None or not qty or ts is None:
                        continue
                    out.append({"market_id": m.id, "ts": ts, "price": price, "qty": qty,
                                "taker_buys_yes": side == "yes", "id": t.get("trade_id")})
                cursor = d.get("cursor")
                if not cursor or not d.get("trades"):
                    break
        return out

    # ---------- normalisering ----------
    def norm_market(self, m: dict, fee_rate: float, series: Optional[str] = None) -> Market:
        yes_bid = clean_bid(_px(m, "yes_bid"))
        yes_ask = clean_ask(_px(m, "yes_ask"))
        no_bid = clean_bid(_px(m, "no_bid"))
        no_ask = clean_ask(_px(m, "no_ask"))
        if no_ask is None and yes_bid is not None:
            no_ask = round(1 - yes_bid, 4)
        if no_bid is None and yes_ask is not None:
            no_bid = round(1 - yes_ask, 4)
        return Market(
            venue=VENUE,
            id=m["ticker"],
            title=m.get("yes_sub_title") or m.get("subtitle") or m.get("title") or m["ticker"],
            yes_bid=yes_bid, yes_ask=yes_ask, no_bid=no_bid, no_ask=no_ask,
            yes_ask_size=_size(m, "yes_ask_size"),
            # NEJ köps mot den som lägger JA-bud, så storleken är JA-budets storlek
            no_ask_size=_size(m, "yes_bid_size"),
            # Förväntat avgörande (t.ex. matchslut) ligger ofta långt före formell stängning
            close_ts=min([t for t in (parse_ts(m.get("close_time")),
                                      parse_ts(m.get("expected_expiration_time"))) if t] or [None]),
            strike_type=m.get("strike_type"),
            floor_strike=fnum(m.get("floor_strike")),
            cap_strike=fnum(m.get("cap_strike")),
            fee_rate=fee_rate,
            fee_round_cent=True,
            group=_group(m),
            volume_usd=(_size(m, "volume_24h") or 0.0) * (
                ((yes_bid or 0) + (yes_ask or 0)) / 2 if yes_bid and yes_ask else 0.5),
            series=series,
        )

    def _active(self, m: dict) -> bool:
        return str(m.get("status", "")).lower() in ("active", "open")

    # ---------- hämtning ----------
    def fetch_events(self) -> list[Event]:
        out: list[Event] = []
        cursor = None
        pages = 0
        while True:
            params = {"status": "open", "with_nested_markets": "true", "limit": 200}
            if cursor:
                params["cursor"] = cursor
            d = self.http.get_json(f"{BASE}/events", params)
            for e in d.get("events", []):
                ev = self._norm_event(e)
                if ev and ev.markets:
                    out.append(ev)
            pages += 1
            cursor = d.get("cursor")
            if not cursor or not d.get("events"):
                break
        log.info("Kalshi: %d event (%d sidor)", len(out), pages)
        return out

    def _norm_event(self, e: dict) -> Optional[Event]:
        series = e.get("series_ticker")
        # Avgiftsmultiplikator hämtas först när en möjlighet hittas (se refresh)
        mkts = [self.norm_market(m, self.cfg["kalshi_taker_rate"], series)
                for m in e.get("markets") or [] if self._active(m)]
        return Event(
            venue=VENUE,
            id=e["event_ticker"],
            title=e.get("title", e["event_ticker"]),
            mutually_exclusive=bool(e.get("mutually_exclusive")),
            markets=mkts,
            url=f"https://kalshi.com/markets/{(series or '').lower()}",
            series=series,
        )

    def refresh(self, ev: Event, market_ids: list[str]) -> dict[str, Market]:
        """Hämta färska priser + rätt avgift för de marknader en möjlighet använder."""
        rate = self.fee_rate(ev.series)
        out: dict[str, Market] = {}
        for i in range(0, len(market_ids), 100):
            chunk = market_ids[i:i + 100]
            d = self.http.get_json(f"{BASE}/markets", {"tickers": ",".join(chunk), "limit": 1000})
            for m in d.get("markets", []):
                if self._active(m):
                    out[m["ticker"]] = self.norm_market(m, rate, ev.series)
        return out

    def resolution(self, market_id: str) -> Optional[float]:
        """Returnerar JA-sidans utbetalning (0..1) om avgjord, annars None."""
        d = self.http.get_json(f"{BASE}/markets/{market_id}")
        m = d.get("market", d)
        status = str(m.get("status", "")).lower()
        if status not in ("determined", "finalized", "settled", "amended"):
            return None
        res = str(m.get("result", "")).lower()
        if res == "yes":
            return 1.0
        if res == "no":
            return 0.0
        v = fnum(m.get("settlement_value_dollars"))
        if v is None:
            v = fnum(m.get("settlement_value"))
            v = v / 100 if v is not None else None
        return v
