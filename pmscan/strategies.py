"""Detektorer för interna inkonsekvenser.

ME_ALLA_NEJ  Ömsesidigt uteslutande utfall (högst ett blir JA). Köp NEJ på varje
             utfall där det lönar sig. Med k ben betalar paketet minst k-1.
             Vinst ≈ summan av JA-buden - 1 - avgifter. Garanterad om utfallen
             verkligen är ömsesidigt uteslutande.

ME_ALLA_JA   Samma typ av event: köp JA på alla utfall för < 1 dollar totalt.
             Betalar 1 ENDAST om exakt ett utfall blir JA, dvs om listan är
             uttömmande. Annars kan allt bli NEJ och du förlorar insatsen.
             Flaggas därför som overifierad.

TRAPPA       Tröskelmarknader i samma event (t.ex. "BTC över 90k" och "över 100k").
             P(X > a) måste vara >= P(X > b) när a < b. Köp JA(a) + NEJ(b):
             betalar alltid minst 1. Vinst om totalpriset < 1.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

from .common import Event, Market, taker_fee

FLAG_UNVERIFIED = "OUTTOMMANDE_EJ_VERIFIERAT"


@dataclass
class Leg:
    market_id: str
    title: str
    side: str          # "yes" | "no"
    price: float
    size: Optional[float]
    fee_rate: float
    fee_round_cent: bool


@dataclass
class Opportunity:
    strategy: str
    venue: str
    event_id: str
    event_title: str
    url: str
    legs: list[Leg]
    payout_worst: float      # utbetalning per paket i sämsta fall
    payout_assumed: float    # utbetalning per paket under strategins antagande
    flags: list[str] = field(default_factory=list)
    close_ts: Optional[float] = None

    @property
    def key(self) -> str:
        legs = ",".join(sorted(f"{l.side}:{l.market_id}" for l in self.legs))
        return f"{self.venue}|{self.strategy}|{self.event_id}|{legs}"

    def unit_edge(self) -> float:
        """Vinst per paket (antaget utfall), oavrundade avgifter."""
        cost = sum(l.price + taker_fee(l.price, 1, l.fee_rate, False) for l in self.legs)
        return self.payout_assumed - cost

    def max_qty(self, max_stake: float) -> int:
        per_set = sum(l.price for l in self.legs)
        if per_set <= 0:
            return 0
        sizes = [l.size for l in self.legs if l.size is not None]
        q = max_stake / per_set
        if sizes:
            q = min(q, min(sizes))
        return int(math.floor(q))

    def evaluate(self, qty: int, slippage: float = 0.0) -> dict:
        cost = fees = 0.0
        for l in self.legs:
            p = min(l.price + slippage, 0.999)
            f = taker_fee(p, qty, l.fee_rate, l.fee_round_cent)
            cost += p * qty + f
            fees += f
        pw = qty * self.payout_worst - cost
        pa = qty * self.payout_assumed - cost
        return {
            "qty": qty, "cost": cost, "fees": fees,
            "profit_worst": pw, "profit_assumed": pa,
            "roi_worst": pw / cost if cost else 0.0,
            "roi_assumed": pa / cost if cost else 0.0,
        }


def _close(markets: list[Market]) -> Optional[float]:
    ts = [m.close_ts for m in markets if m.close_ts]
    return max(ts) if ts else None


def _leg(m: Market, side: str) -> Optional[Leg]:
    price = m.yes_ask if side == "yes" else m.no_ask
    size = m.yes_ask_size if side == "yes" else m.no_ask_size
    if price is None:
        return None
    return Leg(m.id, m.title, side, price, size, m.fee_rate, m.fee_round_cent)


def me_all_no(ev: Event, max_legs: int) -> Optional[Opportunity]:
    if not ev.mutually_exclusive or len(ev.markets) < 2:
        return None
    legs = []
    for m in ev.markets:
        l = _leg(m, "no")
        if l is None:
            continue
        # Benet bidrar med (1 - pris - avgift) till vinsten i sämsta fall
        if 1 - l.price - taker_fee(l.price, 1, l.fee_rate, False) > 0:
            legs.append(l)
    if len(legs) < 2:
        return None
    # Ta de mest lönsamma benen först om vi har ett tak
    legs.sort(key=lambda l: l.price)
    legs = legs[:max_legs]
    k = len(legs)
    used = [m for m in ev.markets if m.id in {l.market_id for l in legs}]
    opp = Opportunity("ME_ALLA_NEJ", ev.venue, ev.id, ev.title, ev.url, legs,
                      payout_worst=k - 1, payout_assumed=k - 1, close_ts=_close(used))
    return opp if opp.unit_edge() > 0 else None


def me_all_yes(ev: Event, max_legs: int) -> Optional[Opportunity]:
    if not ev.mutually_exclusive or len(ev.markets) < 2 or len(ev.markets) > max_legs:
        return None
    legs = [_leg(m, "yes") for m in ev.markets]
    if any(l is None for l in legs):
        return None   # kan inte köpa hela paketet
    flags = [] if ev.exhaustive_verified else [FLAG_UNVERIFIED]
    opp = Opportunity("ME_ALLA_JA", ev.venue, ev.id, ev.title, ev.url, legs,
                      payout_worst=1.0 if ev.exhaustive_verified else 0.0,
                      payout_assumed=1.0, flags=flags, close_ts=_close(ev.markets))
    return opp if opp.unit_edge() > 0 else None


def ladder(ev: Event) -> Optional[Opportunity]:
    """Bästa monotonicitetsbrottet i eventet. Jämför bara marknader med samma
    underliggande (samma lag/spelare), annars blir det falsklarm."""
    if ev.mutually_exclusive:
        return None
    groups: dict = {}
    for m in ev.markets:
        groups.setdefault(m.group, []).append(m)
    pairs = []
    for mk in groups.values():
        up = sorted([m for m in mk if m.strike_type in ("greater", "greater_or_equal")
                     and m.floor_strike is not None], key=lambda m: m.floor_strike)
        down = sorted([m for m in mk if m.strike_type in ("less", "less_or_equal")
                       and m.cap_strike is not None], key=lambda m: m.cap_strike)
        # "över": lägre tröskel a ska vara minst lika trolig som högre b -> JA(a) + NEJ(b)
        for i, a in enumerate(up):
            for b in up[i + 1:]:
                if b.floor_strike > a.floor_strike:
                    pairs.append((a, b))
        # "under": högre tröskel b ska vara minst lika trolig som lägre a -> JA(b) + NEJ(a)
        for i, a in enumerate(down):
            for b in down[i + 1:]:
                if b.cap_strike > a.cap_strike:
                    pairs.append((b, a))
    best: Optional[Opportunity] = None
    for yes_m, no_m in pairs:
        ly, ln = _leg(yes_m, "yes"), _leg(no_m, "no")
        if ly is None or ln is None:
            continue
        opp = Opportunity("TRAPPA", ev.venue, ev.id, ev.title, ev.url, [ly, ln],
                          payout_worst=1.0, payout_assumed=1.0,
                          close_ts=_close([yes_m, no_m]))
        if opp.unit_edge() > 0 and (best is None or opp.unit_edge() > best.unit_edge()):
            best = opp
    return best


def detect(ev: Event, max_legs: int) -> list[Opportunity]:
    out = []
    for fn in (lambda e: me_all_no(e, max_legs), lambda e: me_all_yes(e, max_legs), ladder):
        o = fn(ev)
        if o:
            out.append(o)
    return out


def rebuild(opp: Opportunity, fresh: dict[str, Market]) -> Optional[Opportunity]:
    """Bygg om möjligheten med färska priser/storlekar. None om något ben saknas."""
    legs = []
    for l in opp.legs:
        m = fresh.get(l.market_id)
        if m is None:
            return None
        nl = _leg(m, l.side)
        if nl is None:
            return None
        legs.append(nl)
    return Opportunity(opp.strategy, opp.venue, opp.event_id, opp.event_title, opp.url, legs,
                       opp.payout_worst, opp.payout_assumed, list(opp.flags), opp.close_ts)
