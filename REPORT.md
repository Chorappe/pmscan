# pmscan-rapport

Uppdaterad 2026-12-22 17:30

```
PERIOD  2026-12-03 13:38  ->  2026-12-22 17:25   (842 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         108       38.9%   199.4%      4.52    91/108          890 min
ME_ALLA_JA    polymarket     161        8.6%   191.7%      1.99   105/161         1602 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1421      407.06       58  -233.66 -18.7%        27         3.6
ME_ALLA_JA    polymarket     112     2987      200.35       34   -99.02  -8.8%        14         4.0

Totalt avgjort: P&L -332.68 $ på 2367 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -38.72 $  ME_ALLA_JA   Denver vs Las Vegas: Most Receiving Yards  https://kalshi.com/markets/kxnflmostrecyds

11 öppna affärer har passerat stängningstid men väntar på avgörande (321 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         286  39499     101     0.3%      124      9.59   -10.46    0.11    -0.98      238      265
A     polymarket     286  37744     239     0.6%      402     13.58   -41.49    0.00   -27.91      413      418
B     kalshi         286  16608    5538    33.3%    70919   2023.14 -1597.89   43.65   381.60     2804     3613
B     polymarket     286  16408    4069    24.8%    46426   1889.47 -2888.42    0.00  -998.95     1978     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 5700 lagda, 260 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -81.68 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
```
