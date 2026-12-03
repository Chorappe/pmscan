"""Felsökning: spara rådata för några Kalshi-event med tröskelmarknader."""
import json, requests
B = "https://api.elections.kalshi.com/trade-api/v2"
out = {}
for s in ["KXNFLSPREAD", "KXNFLRSHYDS", "KXNFLTEAMTOTAL", "KXUCLSPREAD", "KXNFLPLAYOFFSEED"]:
    try:
        d = requests.get(f"{B}/events", params={"series_ticker": s, "status": "open", "with_nested_markets": "true", "limit": 1}, timeout=20).json()
        out[s] = d.get("events", [])[:1]
    except Exception as e:
        out[s] = str(e)
# också ett godtyckligt event där trappdetektorn slog till: sök på titel
d = requests.get(f"{B}/events", params={"status": "open", "with_nested_markets": "true", "limit": 200}, timeout=30).json()
keep = ["ticker","event_ticker","title","subtitle","yes_sub_title","no_sub_title","strike_type","floor_strike","cap_strike","custom_strike","functional_strike","rules_primary","yes_bid_dollars","yes_ask_dollars","status"]
def slim(ev):
    return {"event_ticker": ev.get("event_ticker"), "series_ticker": ev.get("series_ticker"), "title": ev.get("title"),
            "mutually_exclusive": ev.get("mutually_exclusive"),
            "markets": [{k: m.get(k) for k in keep} for m in (ev.get("markets") or [])[:8]]}
res = {k: [slim(e) for e in v] if isinstance(v, list) else v for k, v in out.items()}
res["_sample_titles"] = sorted({e.get("series_ticker") for e in d.get("events", [])})[:80]
json.dump(res, open("kalshi_dump.json", "w"), indent=1, ensure_ascii=False)
