# pmscan-rapport

Uppdaterad 2026-12-27 11:50

```
PERIOD  2026-12-03 13:38  ->  2026-12-27 11:44   (1116 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         138       35.0%   183.0%      5.09   116/138          959 min
ME_ALLA_JA    polymarket     188        8.6%   203.5%      1.78   123/188         1837 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          48     2052      760.35       71  -248.83 -15.9%        32         3.7
ME_ALLA_JA    polymarket     115     2999      205.48       37   -97.62  -8.4%        14         4.3

Totalt avgjort: P&L -346.45 $ på 2722 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

4 öppna affärer har passerat stängningstid men väntar på avgörande (123 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         423  59491     124     0.2%      153     11.65   -13.13    0.11    -1.60      274      274
A     polymarket     423  54763     413     0.8%      718     25.28  -103.68    0.00   -78.40      614      614
B     kalshi         423  24385    7581    31.1%    91931   2631.75 -2288.78   51.96   291.00     3305     3613
B     polymarket     423  24365    5619    23.1%    63282   2492.05 -4027.59    0.00 -1535.54     2319     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 8440 lagda, 427 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -106.47 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -89.78 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -83.41 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
