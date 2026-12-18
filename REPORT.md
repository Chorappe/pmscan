# pmscan-rapport

Uppdaterad 2026-12-18 23:58

```
PERIOD  2026-12-03 13:38  ->  2026-12-18 23:53   (622 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          96       43.4%   234.1%      5.25    82/96          1102 min
ME_ALLA_JA    polymarket     143        7.9%   191.7%      1.99    88/143          874 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          39     1398      423.87       43  -186.49 -23.7%        20         2.9
ME_ALLA_JA    polymarket      99     2671      179.85       30   -81.99  -8.4%        12         3.6

Totalt avgjort: P&L -268.48 $ på 1758 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         177  23303      90     0.4%      109      8.52    -6.76    0.11     1.65      247      265
A     polymarket     177  24224     153     0.6%      237      9.10    -0.71    0.00     8.39      255      255
B     kalshi         177  10373    4075    39.3%    53799   1525.49 -1253.23   33.05   239.21     3339     3339
B     polymarket     177  10184    2724    26.7%    31300   1310.54 -1828.68    0.00  -518.14     2077     2435
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 3520 lagda, 178 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -78.08 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.78 $  B kalshi      Will Trump's approval rating increase this week? (12/11-12/18) | Above 36.9%
```
