"""Inställningar. Ändra här, eller skicka --set NYCKEL=VÄRDE på kommandoraden."""

CONFIG = {
    # Vilka plattformar som skannas
    "venues": ["kalshi", "polymarket"],

    # Hur ofta loopen kör (sekunder)
    "scan_interval_s": 300,
    # Kör avräkning (kolla om marknader avgjorts) var N:e skanning
    "settle_every_n_scans": 6,

    # Filtrering av möjligheter (räknas EFTER avgifter)
    "min_roi": 0.01,            # minst 1 % avkastning på insatt kapital i värsta fall
    "min_profit_usd": 0.25,     # minst så här mycket vinst per pappersaffär
    "max_days_to_close": 120,   # ignorera marknader som stänger längre fram
    "max_legs": 25,             # fler ben = större risk att inte få alla fyllda

    # Pappershandel
    "paper_max_stake_usd": 100.0,        # max kapital per pappersaffär
    "paper_max_open_exposure_usd": 3000, # tak för låst papperskapital PER strategi och plattform
    "paper_slippage_per_leg": 0.0,       # extra pris per ben vid papperfyll (0.01 = 1 cent)
    # Öppna pappersaffärer även för strategier som kräver att utfallen är uttömmande
    # (köp-alla-JA). De loggas separat så du ser om de förlorar.
    "paper_trade_unverified": True,

    # Avgifter
    "kalshi_taker_rate": 0.07,          # multipliceras med seriens fee_multiplier
    "polymarket_default_rate": 0.05,    # används om marknaden har avgifter men ingen rate anges
    "kalshi_maker_rate": 0.0175,        # maker-avgift i serier som har det (annars 0)

    # ---- Market making-simulering (mm) ----
    "mm_enabled": True,
    # B: spreadhandel i enskilda marknader
    "mm_b_markets_per_venue": 30,
    "mm_b_min_spread": 0.03,       # bara marknader med minst så här bred spread
    "mm_b_max_spread": 0.20,
    "mm_b_min_volume_usd": 500,    # omsättning senaste 24 h
    "mm_b_mid_range": [0.08, 0.92],
    "mm_quote_usd": 20,            # storlek per bud
    "mm_max_inventory_usd": 60,    # max position per marknad innan vi slutar köpa/sälja åt det hållet
    "mm_min_days_to_close": 1.0,   # undvik marknader nära avgörande (t.ex. matcher som pågår)
    "mm_max_days_to_close": 90,
    # A: inkonsekvenser via bud (paket av bud som ger vinst om alla fylls)
    "mm_a_packages_per_venue": 10,
    "mm_a_package_usd": 50,
    "mm_a_min_margin": 0.01,       # minsta vinst per paket (per kontrakt) om allt fylls
    "mm_a_max_legs": 15,
    "mm_a_max_leg_spread": 0.10,   # varje ben måste ha en levande orderbok (bud och utbud nära varandra)

    # ---- Realtidstest på Polymarket (rt) ----
    "rt_db_path": "rt.sqlite",
    "rt_markets": 30,              # antal marknader som bevakas samtidigt
    "rt_min_spread": 0.03,
    "rt_max_spread": 0.20,
    "rt_min_volume_usd": 1000,
    "rt_mid_range": [0.08, 0.92],
    "rt_min_days_to_close": 1.0,
    "rt_max_days_to_close": 90,
    # kategorier som förlorade i timsimuleringen hoppas över
    "rt_exclude_tags": ["sports", "politics", "elections", "news", "world", "geopolitics",
                        "soccer", "nba", "nfl", "nhl", "mlb", "tennis", "cricket", "esports", "ufc"],
    "rt_latency_s": 1.0,           # nya/flyttade bud gäller först efter denna fördröjning
    "rt_skew_per_usd": 0.001,      # flytta buden 0,1 cent per dollar i lager (bort från lagret)
    # spärrar (från dokumentet, 10 000 kr ≈ 1 000 $)
    "rt_capital_usd": 1000,
    "rt_order_usd": 10,            # max orderstorlek
    "rt_max_pos_usd": 30,          # max position per marknad
    "rt_max_total_usd": 500,       # max total exponering
    "rt_daily_loss_usd": 20,       # daglig förlustgräns -> paus till nästa dygn (UTC)
    "rt_max_drawdown_usd": 100,    # max nedgång från topp -> fullt stopp
    "rt_price_floor": 0.03,
    "rt_price_cap": 0.97,
    "rt_stale_s": 15,              # inget meddelande alls (inte ens PONG) -> dra alla bud
    "rt_fast_move": 0.03,          # mittpris rör sig mer än så ...
    "rt_fast_window_s": 10,        # ... inom så här många sekunder ...
    "rt_pull_s": 60,               # ... -> dra buden i marknaden så länge

    # HTTP
    "http_timeout_s": 20,
    "http_min_interval_s": 0.25,  # minsta tid mellan anrop (snällt mot API:erna)

    "db_path": "pmscan.sqlite",
    "log_path": "pmscan.log",
}
