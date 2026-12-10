"""Polymarket: Gamma-API för marknadslistor, CLOB-API för orderböcker. Bara läsning."""
from __future__ import annotations

import logging
from typing import Optional

from .common import Event, Http, Market, clean_ask, clean_bid, dig, fnum, maybe_json, parse_ts

log = logging.getLogger("pmscan.polymarket")

GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
DATA = "https://data-api.polymarket.com"
VENUE = "polymarket"


class Polymarket:
    def __init__(self, http: Http, cfg: dict):
        self.http = http
        self.cfg = cfg

    # ---------- avgifter ----------
    def _fee_rate(self, m: dict) -> float:
        enabled = dig(m, "feesEnabled", "trading.feesEnabled")
        rate = fnum(dig(m, "feeSchedule.rate", "trading.feeSchedule.rate"))
        if rate is not None:
            return rate if enabled is not False else 0.0
        if enabled:
            return self.cfg["polymarket_default_rate"]
        return 0.0

    # ---------- normalisering ----------
    def _tradable(self, m: dict) -> bool:
        if dig(m, "closed", "state.closed") is True:
            return False
        if dig(m, "active", "state.active") is False:
            return False
        if dig(m, "acceptingOrders", "state.acceptingOrders") is False:
            return False
        if dig(m, "enableOrderBook", "state.enableOrderBook") is False:
            return False
        return True

    def norm_market(self, m: dict) -> Market:
        yes_bid = clean_bid(fnum(dig(m, "bestBid", "trading.bestBid")))
        yes_ask = clean_ask(fnum(dig(m, "bestAsk", "trading.bestAsk")))
        tokens = maybe_json(dig(m, "clobTokenIds", default=None)) or []
        outcomes = maybe_json(dig(m, "outcomes", default=None)) or ["Yes", "No"]
        tok_yes = tok_no = None
        if isinstance(tokens, list) and len(tokens) == 2:
            if isinstance(outcomes, list) and len(outcomes) == 2 and str(outcomes[0]).lower() == "no":
                tok_no, tok_yes = tokens
            else:
                tok_yes, tok_no = tokens
        return Market(
            venue=VENUE,
            id=str(m.get("id")),
            title=m.get("groupItemTitle") or m.get("question") or str(m.get("id")),
            yes_bid=yes_bid, yes_ask=yes_ask,
            no_bid=round(1 - yes_ask, 4) if yes_ask is not None else None,
            no_ask=round(1 - yes_bid, 4) if yes_bid is not None else None,
            close_ts=parse_ts(dig(m, "endDate", "endDateIso")),
            fee_rate=self._fee_rate(m),
            fee_round_cent=False,
            token_yes=tok_yes, token_no=tok_no,
            volume_usd=fnum(dig(m, "volume24hr", "volume24hrClob", "trading.volume24hr")) or 0.0,
            tick=fnum(dig(m, "orderPriceMinTickSize", "trading.orderPriceMinTickSize")) or 0.01,
            condition_id=dig(m, "conditionId", "condition_id"),
        )

    def maker_rate(self, series=None) -> float:
        return 0.0   # Polymarket tar ingen avgift av den som lägger bud (belöningar ignoreras)

    def trades(self, markets: list, since: float) -> list[dict]:
        """Avslut (taker-sidan) sedan `since` via Data API v2, max 20 marknader per anrop."""
        by_cond = {m.condition_id: m for m in markets if m.condition_id}
        conds = list(by_cond)
        out = []
        for i in range(0, len(conds), 20):
            chunk = conds[i:i + 20]
            cursor = None
            for _ in range(20):
                params = {"condition": ",".join(chunk), "taker_only": "true"}
                if cursor:
                    params["cursor"] = cursor
                else:
                    params["limit"] = 1000
                d = self.http.get_json(f"{DATA}/v2/trades", params)
                rows = (d.get("data") or []) if isinstance(d, dict) else (d or [])
                oldest = None
                for t in rows:
                    ts = fnum(t.get("timestamp"))
                    if ts and ts > 1e12:
                        ts /= 1000
                    oldest = ts if oldest is None else min(oldest, ts or oldest)
                    m = by_cond.get(t.get("condition_id") or t.get("conditionId"))
                    price, qty = fnum(t.get("price")), fnum(t.get("size"))
                    if m is None or ts is None or ts <= since or price is None or not qty:
                        continue
                    tok = str(t.get("token_id") or t.get("asset") or "")
                    is_yes = (tok == m.token_yes) if m.token_yes and tok else fnum(t.get("outcome_index")) == 0
                    buy = str(t.get("side", "")).upper() == "BUY"
                    out.append({"market_id": m.id, "ts": ts, "qty": qty,
                                "price": price if is_yes else round(1 - price, 6),
                                "taker_buys_yes": buy if is_yes else not buy,
                                "id": t.get("transaction_hash")})
                cursor = (d.get("pagination") or {}).get("next_cursor") if isinstance(d, dict) else None
                if not cursor or not rows or (oldest is not None and oldest <= since):
                    break
        return out

    def _is_negrisk(self, e: dict) -> bool:
        if e.get("negRisk") or e.get("enableNegRisk"):
            return True
        return any(dig(m, "negRisk", "state.negRisk") for m in e.get("markets") or [])

    def _norm_event(self, e: dict) -> Optional[Event]:
        raw = e.get("markets") or []
        # Om någon marknad redan avgjorts som JA är eventet i praktiken klart
        for m in raw:
            if dig(m, "closed", "state.closed"):
                prices = maybe_json(m.get("outcomePrices")) or []
                if isinstance(prices, list) and prices and fnum(prices[0]) == 1.0:
                    return None
        mkts = [self.norm_market(m) for m in raw if self._tradable(m)]
        return Event(
            venue=VENUE,
            id=str(e.get("id")),
            title=e.get("title", ""),
            mutually_exclusive=self._is_negrisk(e),
            markets=mkts,
            url=f"https://polymarket.com/event/{e.get('slug', '')}",
        )

    # ---------- hämtning ----------
    def _iter_raw_events(self):
        limit = 100
        try:
            offset = 0
            while True:
                d = self.http.get_json(f"{GAMMA}/events",
                                       {"closed": "false", "active": "true",
                                        "limit": limit, "offset": offset})
                items = d if isinstance(d, list) else d.get("events") or d.get("data") or []
                yield from items
                if len(items) < limit:
                    return
                offset += limit
        except Exception as e:  # noqa: BLE001
            log.warning("Gamma /events misslyckades (%s), provar /events/keyset", e)
        cursor = None
        while True:
            params = {"closed": "false", "limit": limit}
            if cursor:
                params["after_cursor"] = cursor
            d = self.http.get_json(f"{GAMMA}/events/keyset", params)
            items = d if isinstance(d, list) else d.get("events") or d.get("data") or []
            yield from items
            cursor = None if isinstance(d, list) else d.get("next_cursor")
            if not cursor or not items:
                return

    def fetch_events(self) -> list[Event]:
        out, seen = [], set()
        for e in self._iter_raw_events():
            eid = str(e.get("id"))
            if eid in seen:
                continue
            seen.add(eid)
            ev = self._norm_event(e)
            if ev and ev.markets:
                out.append(ev)
        log.info("Polymarket: %d event", len(out))
        return out

    def _book(self, token: str) -> tuple[Optional[float], Optional[float], Optional[float], Optional[float]]:
        d = self.http.get_json(f"{CLOB}/book", {"token_id": token})
        bids = [(fnum(x["price"]), fnum(x["size"])) for x in d.get("bids", [])]
        asks = [(fnum(x["price"]), fnum(x["size"])) for x in d.get("asks", [])]
        bb = max(bids, default=(None, None), key=lambda x: x[0] or 0)
        ba = min(asks, default=(None, None), key=lambda x: x[0] if x[0] is not None else 9)
        return bb[0], bb[1], ba[0], ba[1]

    def refresh(self, ev: Event, market_ids: list[str]) -> dict[str, Market]:
        """Läs orderboken för JA-token och härled NEJ-priser (komplementära böcker)."""
        by_id = {m.id: m for m in ev.markets}
        out: dict[str, Market] = {}
        for mid in market_ids:
            m = by_id.get(mid)
            if not m or not m.token_yes:
                continue
            bid, bid_sz, ask, ask_sz = self._book(m.token_yes)
            bid, ask = clean_bid(bid), clean_ask(ask)
            out[mid] = Market(
                venue=VENUE, id=m.id, title=m.title,
                yes_bid=bid, yes_ask=ask,
                no_bid=round(1 - ask, 4) if ask is not None else None,
                no_ask=round(1 - bid, 4) if bid is not None else None,
                yes_ask_size=ask_sz, no_ask_size=bid_sz,
                close_ts=m.close_ts, fee_rate=m.fee_rate, fee_round_cent=False,
                token_yes=m.token_yes, token_no=m.token_no,
            )
        return out

    def resolution(self, market_id: str) -> Optional[float]:
        d = self.http.get_json(f"{GAMMA}/markets/{market_id}")
        if not dig(d, "closed", "state.closed"):
            return None
        prices = maybe_json(d.get("outcomePrices")) or []
        outcomes = maybe_json(d.get("outcomes")) or ["Yes", "No"]
        if not isinstance(prices, list) or len(prices) != 2:
            return None
        p = [fnum(x) for x in prices]
        if None in p or sorted(p) not in ([0.0, 1.0], [0.5, 0.5]):
            return None   # inte slutligt avgjord än (priser rör sig fortfarande)
        yes_idx = 1 if str(outcomes[0]).lower() == "no" else 0
        return p[yes_idx]
