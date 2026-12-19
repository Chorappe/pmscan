# pmscan-rapport

Uppdaterad 2026-12-19 04:34

```
PERIOD  2026-12-03 13:38  ->  2026-12-19 04:29   (634 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          99       39.6%   199.4%      4.60    83/99          1029 min
ME_ALLA_JA    polymarket     144        7.9%   196.3%      2.05    88/144         1024 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          40     1416      435.01       44  -178.81 -20.1%        20         2.9
ME_ALLA_JA    polymarket      99     2671      179.85       30   -81.99  -8.4%        12         3.6

Totalt avgjort: P&L -260.80 $ på 1862 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         183  24196      91     0.4%      109      8.55    -6.04    0.11     2.40      249      265
A     polymarket     183  24997     157     0.6%      247      9.47    -7.69    0.00     1.78      257      267
B     kalshi         183  10722    4168    38.9%    55066   1550.09 -1223.46   34.05   292.58     3374     3412
B     polymarket     183  10528    2795    26.5%    32219   1352.54 -1980.98    0.00  -628.45     2216     2435
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 3640 lagda, 183 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -84.72 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.78 $  B kalshi      Will Trump's approval rating increase this week? (12/11-12/18) | Above 36.9%
```
