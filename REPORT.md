# pmscan-rapport

Uppdaterad 2026-12-13 08:56

```
PERIOD  2026-12-03 13:38  ->  2026-12-13 08:52   (364 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          66       48.4%   235.8%      2.95    57/66           829 min
ME_ALLA_JA    polymarket     101        9.2%   164.7%      2.40    68/101         1897 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          36     1014      298.75       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      74     1894      163.26       24   -64.07  -7.6%        10         2.6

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
A     kalshi          48   5174      34     0.7%       48      4.17    -0.29    0.11     3.77      134      134
A     polymarket      48   6641      61     0.9%       78      3.81    -3.69    0.00     0.12      125      125
B     kalshi          48   2771    1192    43.0%    14525    527.36  -684.11   13.46  -170.21     1315     1363
B     polymarket      48   2772     972    35.1%    12106    489.91  -672.51    0.00  -182.60     1794     1794
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 940 lagda, 69 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
    -35.21 $  B polymarket  Kai Cenat finishes Marvel movie marathon by...? | December 11 (11:59 PM ET)
```
