# pmscan-rapport

Uppdaterad 2027-01-01 23:44

```
PERIOD  2026-12-03 13:38  ->  2027-01-01 23:39   (1402 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         180       35.1%   483.5%      7.11   151/180          854 min
ME_ALLA_JA    polymarket     214        8.8%   208.7%      1.84   142/214         1892 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          56     2752     3395.69      104  -822.01 -29.6%        52         5.4
ME_ALLA_JA    polymarket     115     2999      210.68       50   -99.64  -7.3%        18         7.3

Totalt avgjort: P&L -921.66 $ på 4152 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -106.06 $  ME_ALLA_JA   Who will be the next CEO of FaZe Media, Inc?  https://kalshi.com/markets/kxnewrolefaze
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader

8 öppna affärer har passerat stängningstid men väntar på avgörande (226 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         566  79725     165     0.2%      203     14.80   -14.54    0.11     0.15      263      322
A     polymarket     566  73171     577     0.8%      979     33.79  -137.59    0.00  -103.79      541      648
B     kalshi         566  32496    9620    29.6%   113983   3271.40 -2791.09   70.66   409.66     2882     3613
B     polymarket     566  32579    7729    23.7%    87501   3243.30 -5327.31    0.00 -2084.01     2433     3166
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 11300 lagda, 593 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -127.81 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -86.33 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
