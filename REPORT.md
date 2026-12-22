# pmscan-rapport

Uppdaterad 2026-12-22 08:00

```
PERIOD  2026-12-03 13:38  ->  2026-12-22 07:54   (822 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         107       38.9%   199.4%      4.45    90/107          943 min
ME_ALLA_JA    polymarket     159        8.6%   191.7%      2.12   103/159         1602 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          39     1548      433.19       52  -255.92 -24.9%        25         2.7
ME_ALLA_JA    polymarket     110     2976      198.56       34   -99.02  -8.8%        14         4.0

Totalt avgjort: P&L -354.94 $ på 2146 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -38.72 $  ME_ALLA_JA   Denver vs Las Vegas: Most Receiving Yards  https://kalshi.com/markets/kxnflmostrecyds

17 öppna affärer har passerat stängningstid men väntar på avgörande (541 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         276  38047     101     0.3%      124      9.59    -8.89    0.11     0.59      240      265
A     polymarket     276  36549     226     0.6%      374     12.78   -35.42    0.00   -22.64      389      393
B     kalshi         276  16056    5430    33.8%    69907   1996.06 -1582.60   43.35   370.11     3105     3613
B     polymarket     276  15815    3963    25.1%    45193   1848.93 -2883.94    0.00 -1035.02     2033     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 5500 lagda, 249 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
```
