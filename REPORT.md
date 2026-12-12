# pmscan-rapport

Uppdaterad 2026-12-12 21:20

```
PERIOD  2026-12-03 13:38  ->  2026-12-12 21:15   (350 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          63       50.8%   235.8%      3.03    53/63           838 min
ME_ALLA_JA    polymarket      99        9.2%   155.9%      2.14    67/99          1964 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1004      297.04       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      74     1847      155.29       22   -62.08  -7.5%         9         2.1

Totalt avgjort: P&L -42.38 $ på 1138 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

6 öppna affärer har passerat stängningstid men väntar på avgörande (120 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          41   4402      29     0.7%       43      3.34    -0.02    0.11     3.21      113      114
A     polymarket      41   5627      58     1.0%       76      3.67    -4.10    0.00    -0.43      124      124
B     kalshi          41   2360    1030    43.6%    12375    457.70  -611.43   11.37  -165.10     1305     1363
B     polymarket      41   2367     856    36.2%    10716    442.04  -615.14    0.00  -173.10     1606     1780
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 800 lagda, 63 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
    -35.83 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -33.70 $  B kalshi      Number of Honey Deuces sold at the US Open | Above 650,000 units
```
