# pmscan-rapport

Uppdaterad 2026-12-21 14:34

```
PERIOD  2026-12-03 13:38  ->  2026-12-21 14:29   (782 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         106       39.2%   206.7%      4.30    90/106          986 min
ME_ALLA_JA    polymarket     156        8.1%   196.3%      2.05    98/156         1543 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          40     1518      448.09       50  -222.53 -23.4%        24         2.8
ME_ALLA_JA    polymarket     107     2846      194.86       34   -99.02  -8.8%        14         4.0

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
A     kalshi         256  35118     101     0.3%      124      9.59    -9.67    0.11    -0.20      239      265
A     polymarket     256  34202     211     0.6%      350     11.90   -18.66    0.00    -6.75      360      360
B     kalshi         256  14901    5116    34.3%    66212   1891.01 -1627.80   42.02   221.19     3357     3613
B     polymarket     256  14672    3714    25.3%    42437   1740.10 -2894.42    0.00 -1154.32     2449     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 5100 lagda, 235 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -90.04 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
```
