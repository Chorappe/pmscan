# pmscan-rapport

Uppdaterad 2026-12-16 17:29

```
PERIOD  2026-12-03 13:38  ->  2026-12-16 17:25   (484 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          83       42.9%   234.6%      4.60    71/83           838 min
ME_ALLA_JA    polymarket     121        7.9%   164.7%      2.14    76/121         1026 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          32     1039      204.90       40  -194.28 -27.9%        19         2.9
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
A     kalshi         108  13017      65     0.5%       94      6.98    -4.84    0.11     2.03      197      199
A     polymarket     108  14981     107     0.7%      130      6.07    -5.36    0.00     0.71      193      194
B     kalshi         108   6317    2664    42.2%    33920   1108.39  -821.98   22.91   263.50     2183     2183
B     polymarket     108   6216    1882    30.3%    22013    872.91 -1374.55    0.00  -501.63     2045     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 2140 lagda, 128 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -70.76 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -66.90 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
