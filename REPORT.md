# pmscan-rapport

Uppdaterad 2026-12-31 20:50

```
PERIOD  2026-12-03 13:38  ->  2026-12-31 20:44   (1344 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         169       38.9%   343.7%      6.36   144/169          949 min
ME_ALLA_JA    polymarket     210        9.1%   203.5%      1.83   140/210         1770 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          55     2803     3664.88       95  -644.08 -27.1%        46         4.1
ME_ALLA_JA    polymarket     115     2999      210.25       43   -95.92  -8.0%        15         4.9

Totalt avgjort: P&L -740.00 $ på 3579 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (141 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         537  75552     148     0.2%      173     13.34   -15.96    0.11    -2.73      237      322
A     polymarket     537  69520     526     0.8%      899     31.20  -144.10    0.00  -112.90      428      648
B     kalshi         537  30836    9251    30.0%   109541   3153.46 -2566.74   68.91   517.81     3099     3613
B     polymarket     537  30939    7210    23.3%    81677   3043.62 -5014.74    0.00 -1971.13     2865     2954
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 10720 lagda, 534 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -119.27 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -86.33 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
