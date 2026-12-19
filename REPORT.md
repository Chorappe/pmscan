# pmscan-rapport

Uppdaterad 2026-12-19 17:56

```
PERIOD  2026-12-03 13:38  ->  2026-12-19 17:51   (672 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         100       39.2%   199.4%      4.30    84/100         1062 min
ME_ALLA_JA    polymarket     146        8.0%   198.4%      2.13    91/146         1492 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          41     1427      435.86       44  -178.81 -20.1%        20         2.9
ME_ALLA_JA    polymarket     100     2733      185.97       31   -96.48  -9.8%        13         3.8

Totalt avgjort: P&L -275.29 $ på 1877 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         202  27038      91     0.3%      109      8.55    -6.14    0.11     2.30      249      265
A     polymarket     202  27467     165     0.6%      260      9.61   -13.81    0.00    -4.20      264      267
B     kalshi         202  11812    4370    37.0%    57572   1611.34 -1274.23   34.77   302.35     3557     3557
B     polymarket     202  11602    3031    26.1%    34938   1460.06 -2258.69    0.00  -798.64     2480     2526
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 4020 lagda, 189 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -87.38 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.78 $  B kalshi      Will Trump's approval rating increase this week? (12/11-12/18) | Above 36.9%
```
