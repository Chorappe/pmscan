# pmscan-rapport

Uppdaterad 2026-12-20 21:06

```
PERIOD  2026-12-03 13:38  ->  2026-12-20 21:01   (748 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         103       38.9%   199.4%      4.60    87/103         1071 min
ME_ALLA_JA    polymarket     152        8.0%   196.3%      2.05    95/152         1640 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          43     1524      438.18       45  -177.96 -19.7%        20         2.8
ME_ALLA_JA    polymarket     104     2721      188.61       33   -94.39  -8.5%        13         4.1

Totalt avgjort: P&L -272.35 $ på 2017 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

7 öppna affärer har passerat stängningstid men väntar på avgörande (155 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         239  32568     101     0.3%      124      9.59    -8.44    0.11     1.04      240      265
A     polymarket     239  32194     185     0.6%      307     10.76   -10.81    0.00    -0.06      297      302
B     kalshi         239  13938    4864    34.9%    63252   1790.68 -1391.34   38.52   360.82     3588     3613
B     polymarket     239  13707    3472    25.3%    40058   1662.03 -2717.84    0.00 -1055.82     2684     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 4760 lagda, 217 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -90.04 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.78 $  B kalshi      Will Trump's approval rating increase this week? (12/11-12/18) | Above 36.9%
```
