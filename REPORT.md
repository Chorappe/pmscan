# pmscan-rapport

Uppdaterad 2026-12-21 08:17

```
PERIOD  2026-12-03 13:38  ->  2026-12-21 08:12   (770 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         105       38.9%   206.7%      4.01    89/105         1029 min
ME_ALLA_JA    polymarket     154        8.0%   196.3%      2.05    96/154         1543 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          39     1484      432.19       50  -222.53 -23.4%        24         2.8
ME_ALLA_JA    polymarket     105     2822      191.51       34   -99.02  -8.8%        14         4.0

Totalt avgjort: P&L -321.55 $ på 2072 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -38.72 $  ME_ALLA_JA   Denver vs Las Vegas: Most Receiving Yards  https://kalshi.com/markets/kxnflmostrecyds

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         250  34218     101     0.3%      124      9.59    -8.45    0.11     1.02      240      265
A     polymarket     250  33512     198     0.6%      326     11.25   -14.40    0.00    -3.15      323      323
B     kalshi         250  14570    5060    34.7%    65575   1872.17 -1578.52   41.74   251.91     3332     3613
B     polymarket     250  14332    3623    25.3%    41602   1708.43 -2840.12    0.00 -1131.69     2487     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 4980 lagda, 227 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -90.04 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
```
