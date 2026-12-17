# pmscan-rapport

Uppdaterad 2026-12-17 14:57

```
PERIOD  2026-12-03 13:38  ->  2026-12-17 14:53   (536 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          87       39.6%   190.7%      5.99    75/87           973 min
ME_ALLA_JA    polymarket     126        7.9%   164.7%      2.05    77/126         1640 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          35     1150      257.53       40  -194.28 -27.9%        19         2.9
ME_ALLA_JA    polymarket      90     2409      177.76       28   -60.09  -6.3%        10         2.9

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
A     kalshi         134  16909      68     0.4%      100      7.25    -9.52    0.11    -2.37      195      199
A     polymarket     134  18462     125     0.7%      173      7.34    -4.52    0.00     2.83      225      225
B     kalshi         134   7851    3174    40.4%    41236   1272.97 -1057.66   27.52   187.78     2645     2645
B     polymarket     134   7708    2210    28.7%    25618   1016.69 -1603.11    0.00  -586.42     2125     2163
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 2660 lagda, 148 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.28 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
