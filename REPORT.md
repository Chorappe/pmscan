# pmscan-rapport

Uppdaterad 2026-12-22 06:49

```
PERIOD  2026-12-03 13:38  ->  2026-12-22 06:44   (820 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         107       38.9%   199.4%      4.45    90/107          943 min
ME_ALLA_JA    polymarket     159        8.6%   191.7%      2.12   103/159         1515 min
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
A     kalshi         275  37904     101     0.3%      124      9.59    -9.07    0.11     0.41      240      265
A     polymarket     275  36437     224     0.6%      371     12.68   -33.23    0.00   -20.55      383      393
B     kalshi         275  16000    5417    33.9%    69787   1993.91 -1608.70   43.06   342.15     3047     3613
B     polymarket     275  15757    3950    25.1%    45065   1843.60 -2890.24    0.00 -1046.64     2044     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 5480 lagda, 248 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -96.10 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
```
