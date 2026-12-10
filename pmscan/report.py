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
             f"{'avgjorda':>9}{'P&L $':>9}{'ROI':>7}{'förluster':>10}{'snitt dagar':>12}")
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
        # Genomsnittlig tid kapitalet var låst (årstakt blir missvisande med få affärer)
        days = st.mean([(t["settled_ts"] - t["opened_ts"]) / 86400 for t in se]) if se else 0.0
        tot_pnl += pnl
        tot_cost_settled += cost
        L.append(f"{strat:<14}{venue:<12}{len(op):>6}{sum(t['cost'] for t in op):>9.0f}"
                 f"{sum(t['expected_profit'] for t in op):>12.2f}{len(se):>9}{pnl:>9.2f}"
                 f"{(100*pnl/cost if cost else 0):>6.1f}%{losses:>10}{days:>12.1f}")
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
                 f"({soon[1]:.0f} $). Avräkning körs automatiskt vid varje skanning.")
    mm = build_mm(store)
    if mm:
        L.append(mm)
    return "\n".join(L)


def export_csv(store: Store, prefix: str = "pmscan") -> list[str]:
    files = []
    for table in ("sightings", "trades", "mm_fills", "mm_positions"):
        try:
            rows = store.db.execute(f"SELECT * FROM {table}").fetchall()
        except Exception:  # noqa: BLE001  (tabellen finns inte än)
            continue
        path = f"{prefix}_{table}.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if rows:
                w.writerow(rows[0].keys())
                w.writerows([tuple(r) for r in rows])
        files.append(path)
    return files


def build_mm(store: Store) -> str:
    db = store.db
    try:
        n = db.execute("SELECT COUNT(*) FROM mm_snapshots").fetchone()[0]
    except Exception:  # noqa: BLE001
        return ""
    if not n:
        return ""
    from .mm import MM
    mm = MM(store, {})
    L = ["\nMARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud"]
    L.append(f"{'strat':<6}{'plats':<12}{'körn.':>6}{'bud':>7}{'fyllda':>8}{'fyllgrad':>9}{'oms. $':>9}"
             f"{'spread $':>10}{'lager $':>9}{'avg. $':>8}{'P&L $':>9}{'expo nu':>9}{'expo max':>9}")
    for (strat, venue) in db.execute("SELECT DISTINCT strategy, venue FROM mm_orders ORDER BY 1,2").fetchall():
        runs = db.execute("SELECT COUNT(DISTINCT placed_ts) FROM mm_orders WHERE strategy=? AND venue=?",
                          (strat, venue)).fetchone()[0]
        o = db.execute("SELECT COUNT(*), SUM(filled>0) FROM mm_orders WHERE strategy=? AND venue=? AND status='done'",
                       (strat, venue)).fetchone()
        f = db.execute("SELECT COALESCE(SUM(qty*price),0), COALESCE(SUM(edge),0), COALESCE(SUM(fee),0) "
                       "FROM mm_fills WHERE strategy=? AND venue=?", (strat, venue)).fetchone()
        pnl, expo, _ = mm.pnl(strat, venue)
        peak = db.execute("SELECT COALESCE(MAX(exposure),0) FROM mm_snapshots WHERE strategy=? AND venue=?",
                          (strat, venue)).fetchone()[0]
        inv = pnl + f[2] - f[1]
        done, hit = o[0] or 0, o[1] or 0
        L.append(f"{strat:<6}{venue:<12}{runs:>6}{done:>7}{hit:>8}{(100*hit/done if done else 0):>8.1f}%"
                 f"{f[0]:>9.0f}{f[1]:>10.2f}{inv:>9.2f}{f[2]:>8.2f}{pnl:>9.2f}{expo:>9.0f}{peak:>9.0f}")
    L.append("  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att"
             " priset rörde sig medan vi satt med positionen\n  (negativt = vi blev fyllda av folk som visste"
             " mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.")

    # A: hur ofta fylls hela paketet?
    rows = db.execute("SELECT group_id, COUNT(*) legs, SUM(filled>0) hit, MIN(filled) minf, MAX(size) sz "
                      "FROM mm_orders WHERE strategy='A' AND status='done' GROUP BY group_id").fetchall()
    if rows:
        tot = len(rows)
        any_ = sum(1 for r in rows if r["hit"])
        allr = sum(1 for r in rows if r["hit"] == r["legs"])
        locked = sum(r["minf"] * float(r["group_id"].split("|")[-1]) for r in rows if r["minf"] > 0)
        L.append(f"\nA-PAKET: {tot} lagda, {any_} med minst ett ben fyllt, {allr} med ALLA ben fyllda"
                 f" (garanterad vinst låst: {locked:.2f} $). Delvis fyllda paket = riktad risk.")

    worst = db.execute("SELECT strategy, venue, title, cash + pos*COALESCE(mark,0.5) - fees AS p FROM mm_positions "
                       "ORDER BY p LIMIT 5").fetchall()
    if worst and worst[0]["p"] < 0:
        L.append("\nSÄMSTA MARKNADER (MM)")
        for r in worst:
            if r["p"] >= 0:
                break
            L.append(f"  {r['p']:>8.2f} $  {r['strategy']} {r['venue']:<11} {r['title'][:90]}")
    return "\n".join(L)
