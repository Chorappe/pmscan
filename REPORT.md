# pmscan-rapport

Uppdaterad 2026-12-16 20:29

```
PERIOD  2026-12-03 13:38  ->  2026-12-16 20:24   (492 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          85       42.9%   234.6%      5.99    73/85           838 min
ME_ALLA_JA    polymarket     121        7.9%   164.7%      2.14    76/121         1205 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1146      256.67       40  -194.28 -27.9%        19         2.9
ME_ALLA_JA    polymarket      86     2250      175.29       28   -60.09  -6.3%        10         2.9

Totalt avgjort: P&L -254.37 $ på 1647 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (86 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         112  13616      65     0.5%       94      6.98    -4.36    0.11     2.51      198      199
A     polymarket     112  15544     108     0.7%      131      6.08    -5.49    0.00     0.59      193      195
B     kalshi         112   6554    2760    42.1%    35183   1145.29  -929.59   23.23   192.47     2243     2264
B     polymarket     112   6445    1926    29.9%    22399    888.17 -1338.06    0.00  -449.88     2014     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 2220 lagda, 129 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -71.60 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -67.82 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
