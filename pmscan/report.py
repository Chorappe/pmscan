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


def build_rt(rt_path: str = "rt.sqlite", main_path: str = "pmscan.sqlite") -> str:
    """Rapport för realtidstestet på Polymarket (papper)."""
    import os
    import sqlite3
    import time as _t
    if not os.path.exists(rt_path):
        return "Realtidstestet har inte körts än."
    db = sqlite3.connect(rt_path)
    db.row_factory = sqlite3.Row
    q = lambda s, *a: db.execute(s, a).fetchall()
    fmt = lambda ts: _t.strftime("%Y-%m-%d %H:%M", _t.gmtime(ts)) if ts else "-"
    runs = q("SELECT MIN(start) a, MAX(end) b, COUNT(*) n, SUM(end-start) up, SUM(msgs) msgs, "
             "SUM(trades) tr, SUM(fills) fi FROM rt_runs")[0]
    if not runs["n"]:
        return "Realtidstestet har inte avslutat någon körning än."
    L = ["# Realtidstest Polymarket (papper)", "",
         f"Period {fmt(runs['a'])} till {fmt(runs['b'])} UTC. {runs['n']} körningar, "
         f"{(runs['up'] or 0) / 3600:.1f} timmar i drift, {runs['msgs'] or 0} meddelanden, "
         f"{runs['tr'] or 0} avslut sedda, {runs['fi'] or 0} fyllnader.", ""]
    f = q("SELECT COUNT(*) n, COALESCE(SUM(qty*price),0) turn, COALESCE(SUM(edge),0) edge, "
          "COALESCE(SUM(improved),0) imp FROM rt_fills")[0]
    pos = q("SELECT COALESCE(SUM(cash + pos*COALESCE(mark,0.5) - fees),0) pnl, COALESCE(SUM(fees),0) fees, "
            "SUM(ABS(pos)>1e-9 AND settled=0) open FROM rt_positions")[0]
    snap = q("SELECT COALESCE(MAX(exposure),0) mx FROM rt_snapshots")[0]
    last = q("SELECT exposure FROM rt_snapshots ORDER BY ts DESC LIMIT 1")
    pnl, edge, fees = pos["pnl"], f["edge"], pos["fees"]
    inv = pnl + fees - edge
    L += ["| Mått | Värde |", "| --- | --- |",
          f"| Fyllnader | {f['n']} (varav {f['imp']} där vi låg först i kön) |",
          f"| Omsättning | {f['turn']:.0f} $ |",
          f"| Spreadintäkt | {edge:+.2f} $ |",
          f"| Förlust/vinst när priset rörde sig | {inv:+.2f} $ |",
          f"| Avgifter | {-fees:.2f} $ |",
          f"| **P&L inkl. orealiserat** | **{pnl:+.2f} $** |",
          f"| Exponering nu / max | {(last[0][0] if last else 0):.0f} $ / {snap['mx']:.0f} $ |",
          f"| Öppna positioner | {pos['open'] or 0} |", ""]
    ok = inv >= 0 or abs(inv) < edge
    L += [f"**Stoppkriterium:** prisrörelseförlusten ({inv:+.2f} $) ska vara mindre än spreadintäkten "
          f"({edge:+.2f} $). Läge just nu: {'KLARAR' if ok else 'KLARAR INTE'}.", ""]

    # per dag
    days = {}
    for r in q("SELECT ts, pnl FROM rt_snapshots ORDER BY ts"):
        days[_t.strftime("%Y-%m-%d", _t.gmtime(r["ts"]))] = r["pnl"]
    fd = {r["d"]: r for r in q("SELECT strftime('%Y-%m-%d', ts, 'unixepoch') d, COUNT(*) n, SUM(qty*price) t, "
                                "SUM(edge) e FROM rt_fills GROUP BY d")}
    if days:
        L += ["| Dag (UTC) | Fyllnader | Omsättning $ | Spread $ | P&L dag $ | P&L totalt $ |",
              "| --- | --- | --- | --- | --- | --- |"]
        prev = 0.0
        for d in sorted(days):
            r = fd.get(d)
            L.append(f"| {d} | {r['n'] if r else 0} | {(r['t'] or 0) if r else 0:.0f} | "
                     f"{(r['e'] or 0) if r else 0:+.2f} | {days[d] - prev:+.2f} | {days[d]:+.2f} |")
            prev = days[d]
        L.append("")

    ev = q("SELECT kind, COUNT(*) n FROM rt_events GROUP BY kind ORDER BY n DESC")
    if ev:
        L += ["Händelser: " + ", ".join(f"{r['kind']} {r['n']}" for r in ev), ""]
    halted = q("SELECT value FROM rt_state WHERE key='halted'")
    if halted and halted[0][0] == "1":
        L += ["**ROBOTEN ÄR STOPPAD** efter max nedgång från topp. Inga nya bud läggs förrän den nollställs manuellt.", ""]

    # jämförelse med timsimuleringen under samma period
    if os.path.exists(main_path):
        try:
            m = sqlite3.connect(main_path)
            a = m.execute("SELECT pnl FROM mm_snapshots WHERE strategy='B' AND venue='polymarket' AND ts>=? "
                          "ORDER BY ts LIMIT 1", (runs["a"],)).fetchone()
            b = m.execute("SELECT pnl FROM mm_snapshots WHERE strategy='B' AND venue='polymarket' "
                          "ORDER BY ts DESC LIMIT 1").fetchone()
            if a and b:
                L += [f"Jämförelse: timsimuleringen (B, Polymarket, alla kategorier) ändrades {b[0] - a[0]:+.2f} $ "
                      "under samma period.", ""]
        except sqlite3.Error:
            pass

    rows = q("SELECT title, cash + pos*COALESCE(mark,0.5) - fees p FROM rt_positions "
             "WHERE cash != 0 OR pos != 0 ORDER BY p")
    if rows:
        L += ["Sämsta marknader:"] + [f"- {r['p']:+.2f} $ {r['title'][:90]}" for r in rows[:5]]
        L += ["", "Bästa marknader:"] + [f"- {r['p']:+.2f} $ {r['title'][:90]}" for r in rows[::-1][:5] if r["p"] > 0]
    L += ["", "Papper, inte riktiga pengar. Fyllnad räknas mot riktiga avslut efter 1 s fördröjning."]
    return "\n".join(L)
