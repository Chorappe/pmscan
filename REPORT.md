# pmscan-rapport

Uppdaterad 2026-12-16 18:16

```
PERIOD  2026-12-03 13:38  ->  2026-12-16 18:12   (486 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          84       41.2%   234.6%      4.30    72/84           829 min
ME_ALLA_JA    polymarket     121        7.9%   164.7%      2.14    76/121         1026 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          33     1041      205.31       40  -194.28 -27.9%        19         2.9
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
A     kalshi         109  13167      65     0.5%       94      6.98    -4.54    0.11     2.33      198      199
A     polymarket     109  15124     108     0.7%      131      6.08    -4.12    0.00     1.96      195      195
B     kalshi         109   6375    2687    42.1%    34238   1117.52  -846.38   22.91   248.22     2160     2183
B     polymarket     109   6273    1894    30.2%    22133    877.47 -1375.95    0.00  -498.48     2002     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 2160 lagda, 129 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -71.60 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -64.54 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
```
