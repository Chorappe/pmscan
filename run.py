#!/usr/bin/env python3
"""pmscan: hittar interna inkonsekvenser på Kalshi/Polymarket och pappershandlar dem.

  python run.py scan              en skanning + avräkning
  python run.py loop              kör tills du trycker Ctrl+C
  python run.py settle            kolla om öppna pappersaffärer avgjorts
  python run.py report [--csv]    sammanställning
  --set nyckel=värde              ändra inställning, t.ex. --set venues=kalshi
"""
import argparse
import json
import logging
import sys

from pmscan.config import CONFIG
from pmscan.engine import make_clients, run_loop, run_once, settle_all
from pmscan.paper import Store
from pmscan.report import build, export_csv


def parse_set(cfg, items):
    for it in items or []:
        k, _, v = it.partition("=")
        if k not in cfg:
            sys.exit(f"Okänd inställning: {k}")
        cur = cfg[k]
        if isinstance(cur, list):
            cfg[k] = [x.strip() for x in v.split(",") if x.strip()]
        elif isinstance(cur, bool):
            cfg[k] = v.lower() in ("1", "true", "ja", "yes")
        elif isinstance(cur, (int, float)):
            cfg[k] = type(cur)(float(v))
        else:
            cfg[k] = v


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["scan", "loop", "settle", "report", "config", "rt", "rtreport"])
    ap.add_argument("--set", action="append", metavar="NYCKEL=VÄRDE")
    ap.add_argument("--csv", action="store_true", help="exportera även CSV (report)")
    ap.add_argument("--out", help="skriv rapporten till fil, t.ex. REPORT.md (report)")
    ap.add_argument("--minutes", type=float, default=50, help="körtid för rt")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()

    cfg = dict(CONFIG)
    parse_set(cfg, a.set)

    logging.basicConfig(
        level=logging.DEBUG if a.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(cfg["log_path"], encoding="utf-8")],
    )

    if a.cmd == "config":
        print(json.dumps(cfg, indent=2, ensure_ascii=False))
    elif a.cmd == "scan":
        run_once(cfg)
    elif a.cmd == "loop":
        run_loop(cfg)
    elif a.cmd == "settle":
        settle_all(make_clients(cfg), Store(cfg["db_path"]))
    elif a.cmd == "rt":
        from pmscan.rt import run as rt_run
        rt_run(cfg, a.minutes)
    elif a.cmd == "rtreport":
        from pmscan.report import build_rt
        txt = build_rt(cfg["rt_db_path"], cfg["db_path"])
        print(txt)
        if a.out:
            with open(a.out, "w", encoding="utf-8") as f:
                f.write(txt + "\n")
    elif a.cmd == "report":
        store = Store(cfg["db_path"])
        txt = build(store)
        print(txt)
        if a.out:
            from datetime import datetime
            with open(a.out, "w", encoding="utf-8") as f:
                f.write(f"# pmscan-rapport\n\nUppdaterad {datetime.now():%Y-%m-%d %H:%M}\n\n```\n{txt}\n```\n")
        if a.csv:
            print("\nCSV:", ", ".join(export_csv(store)))


if __name__ == "__main__":
    main()
