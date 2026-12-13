# pmscan-rapport

Uppdaterad 2026-12-13 20:12

```
PERIOD  2026-12-03 13:38  ->  2026-12-13 20:08   (382 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          68       48.4%   223.2%      4.09    59/68           940 min
ME_ALLA_JA    polymarket     103        9.2%   164.7%      2.14    69/103         1705 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          37     1060      303.35       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      76     2008      165.23       24   -64.07  -7.6%        10         2.6

Totalt avgjort: P&L -44.37 $ på 1160 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

7 öppna affärer har passerat stängningstid men väntar på avgörande (127 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          57   6233      41     0.7%       52      4.56    -0.89    0.11     3.55      166      166
A     polymarket      57   7944      67     0.8%       87      4.03     2.09    0.00     6.11      134      138
B     kalshi          57   3297    1377    41.8%    16700    570.53  -768.08   16.03  -213.58     1705     1705
B     polymarket      57   3287    1118    34.0%    13603    560.96  -850.80    0.00  -289.84     1943     1996
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1120 lagda, 75 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
    -36.00 $  B polymarket  What will be the top US Netflix movie this week? (December 15) | Bad Day
```
