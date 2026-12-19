# pmscan-rapport

Uppdaterad 2026-12-19 22:43

```
PERIOD  2026-12-03 13:38  ->  2026-12-19 22:38   (688 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         101       38.9%   199.4%      4.01    85/101         1096 min
ME_ALLA_JA    polymarket     147        8.0%   196.3%      2.12    92/147         1679 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          42     1530      437.02       44  -178.81 -20.1%        20         2.9
ME_ALLA_JA    polymarket     101     2738      186.35       31   -96.48  -9.8%        13         3.8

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
A     kalshi         210  28228      95     0.3%      118      9.09    -9.09    0.11    -0.11      252      265
A     polymarket     210  28538     169     0.6%      273      9.90   -12.13    0.00    -2.24      272      272
B     kalshi         210  12274    4497    36.6%    58908   1655.81 -1170.40   35.03   450.39     3594     3594
B     polymarket     210  12051    3113    25.8%    35958   1506.60 -2287.44    0.00  -780.84     2679     2703
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 4180 lagda, 196 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -90.04 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.78 $  B kalshi      Will Trump's approval rating increase this week? (12/11-12/18) | Above 36.9%
```
