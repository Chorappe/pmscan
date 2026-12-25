# pmscan-rapport

Uppdaterad 2026-12-25 16:36

```
PERIOD  2026-12-03 13:38  ->  2026-12-25 16:30   (1000 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         132       35.0%   183.3%      5.54   110/132          959 min
ME_ALLA_JA    polymarket     181        8.6%   198.4%      1.86   119/181         1705 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          48     1989      752.39       66  -256.38 -17.5%        31         3.8
ME_ALLA_JA    polymarket     115     2999      205.48       37   -97.62  -8.4%        14         4.3

Totalt avgjort: P&L -354.00 $ på 2619 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

4 öppna affärer har passerat stängningstid men väntar på avgörande (123 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         365  51001     115     0.2%      137     10.82   -10.65    0.11     0.06      263      265
A     polymarket     365  47318     340     0.7%      598     21.03   -84.73    0.00   -63.69      483      487
B     kalshi         365  21096    6783    32.2%    84077   2434.19 -2255.02   45.61   133.56     3066     3613
B     polymarket     365  20987    4954    23.6%    55472   2230.92 -3523.13    0.00 -1292.21     2113     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 7280 lagda, 358 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -89.78 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -85.34 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -80.33 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
