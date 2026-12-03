"""Sammanställning för att utvärdera risk/avkastning efter pappersperioden."""
from __future__ import annotations

import csv
import statistics as st
import time
from datetime import datetime

from .paper import Store


def _fmt_ts(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M") if ts else "-"


def _pct(xs, q):
    if not xs:
        return 0.0
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(q * (len(xs) - 1) + 0.5))]


def build(store: Store) -> str:
    db = store.db
    L = []
    s = db.execute("SELECT MIN(ts) a, MAX(ts) b, COUNT(*) n, SUM(error IS NOT NULL) e FROM scans").fetchone()
    if not s["n"]:
        return "Inga skanningar ännu. Kör: python run.py scan"
    L.append(f"PERIOD  {_fmt_ts(s['a'])}  ->  {_fmt_ts(s['b'])}   "
             f"({s['n']} skanningar, {s['e'] or 0} med fel)\n")

    # ---- Möjligheter ----
    L.append("MÖJLIGHETER (unika, efter avgifter)")
    L.append(f"{'strategi':<14}{'plats':<12}{'antal':>6}{'median ROI':>12}{'p90 ROI':>9}"
             f"{'median $':>10}{'klarar +1c':>11}{'livslängd med.':>16}")
    rows = db.execute("""
        SELECT key, strategy, venue, MIN(ts) first, MAX(ts) last, COUNT(*) seen,
               MAX(roi_assumed) roi, MAX(profit_assumed) prof, MAX(profit_slip1c) slip
        FROM sightings GROUP BY key""").fetchall()
    groups: dict = {}
    for r in rows:
        groups.setdefault((r["strategy"], r["venue"]), []).append(r)
    for (strat, venue), rs in sorted(groups.items()):
        rois = [r["roi"] for r in rs]
        profs = [r["prof"] for r in rs]
        ok_slip = sum(1 for r in rs if r["slip"] > 0)
        life = [(r["last"] - r["first"]) / 60 for r in rs]
        L.append(f"{strat:<14}{venue:<12}{len(rs):>6}{100*st.median(rois):>11.1f}%"
                 f"{100*_pct(rois, .9):>8.1f}%{st.median(profs):>10.2f}"
                 f"{ok_slip:>6}/{len(rs):<4}{st.median(life):>12.0f} min")
    L.append("  livslängd = tid mellan första och sista skanning där möjligheten fanns."
             " 0 min = sågs bara en gång (troligen borta innan du hinner agera).\n")

    # ---- Pappersaffärer ----
    L.append("PAPPERSAFFÄRER")
    L.append(f"{'strategi':<14}{'plats':<12}{'öppna':>6}{'låst $':>9}{'förv. vinst':>12}"
             f"{'avgjorda':>9}{'P&L $':>9}{'ROI':>7}{'förluster':>10}{'årstakt':>9}")
    tr = db.execute("SELECT * FROM trades").fetchall()
    tg: dict = {}
    for t in tr:
        tg.setdefault((t["strategy"], t["venue"]), []).append(t)
    tot_pnl = tot_cost_settled = 0.0
    for (strat, venue), ts in sorted(tg.items()):
        op = [t for t in ts if t["status"] == "open"]
        se = [t for t in ts if t["status"] == "settled"]
        pnl = sum(t["pnl"] for t in se)
        cost = sum(t["cost"] for t in se)
        losses = sum(1 for t in se if t["pnl"] < 0)
        # Årstakt: avkastning per kapital-dag (minst 1 dag), uppskalad till 365 dagar
        cap_days = sum(t["cost"] * max((t["settled_ts"] - t["opened_ts"]) / 86400, 1.0) for t in se)
        ann = (pnl / cap_days * 365) if cap_days else 0.0
        tot_pnl += pnl
        tot_cost_settled += cost
        L.append(f"{strat:<14}{venue:<12}{len(op):>6}{sum(t['cost'] for t in op):>9.0f}"
                 f"{sum(t['expected_profit'] for t in op):>12.2f}{len(se):>9}{pnl:>9.2f}"
                 f"{(100*pnl/cost if cost else 0):>6.1f}%{losses:>10}{100*ann:>8.0f}%")
    L.append(f"\nTotalt avgjort: P&L {tot_pnl:.2f} $ på {tot_cost_settled:.0f} $ insatt")

    worst = db.execute("SELECT * FROM trades WHERE status='settled' ORDER BY pnl LIMIT 5").fetchall()
    if worst and worst[0]["pnl"] < 0:
        L.append("\nSTÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)")
        for t in worst:
            if t["pnl"] >= 0:
                break
            L.append(f"  {t['pnl']:>8.2f} $  {t['strategy']:<12} {t['event_title'][:70]}  {t['url']}")

    soon = db.execute("SELECT COUNT(*), COALESCE(SUM(cost),0) FROM trades WHERE status='open' AND close_ts < ?",
                      (time.time(),)).fetchone()
    if soon[0]:
        L.append(f"\n{soon[0]} öppna affärer har passerat stängningstid men väntar på avgörande "
                 f"({soon[1]:.0f} $). Kör: python run.py settle")
    return "\n".join(L)


def export_csv(store: Store, prefix: str = "pmscan") -> list[str]:
    files = []
    for table in ("sightings", "trades"):
        rows = store.db.execute(f"SELECT * FROM {table}").fetchall()
        path = f"{prefix}_{table}.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if rows:
                w.writerow(rows[0].keys())
                w.writerows([tuple(r) for r in rows])
        files.append(path)
    return files
