# pmscan-rapport

Uppdaterad 2026-12-31 10:43

```
PERIOD  2026-12-03 13:38  ->  2026-12-31 10:37   (1322 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         164       41.2%   325.1%      6.71   139/164          929 min
ME_ALLA_JA    polymarket     208        9.0%   203.5%      1.83   138/208         1770 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          51     2624     3149.43       94  -643.41 -27.1%        45         3.8
ME_ALLA_JA    polymarket     115     2999      207.46       41   -96.62  -8.2%        15         4.6

Totalt avgjort: P&L -740.03 $ på 3553 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

3 öppna affärer har passerat stängningstid men väntar på avgörande (116 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         526  74293     144     0.2%      168     12.92   -27.49    0.11   -14.68      306      315
A     polymarket     526  68081     509     0.7%      871     30.18  -146.45    0.00  -116.28      399      648
B     kalshi         526  30214    9122    30.2%   107972   3107.76 -2435.49   68.91   603.36     3408     3613
B     polymarket     526  30319    7032    23.2%    79224   2984.92 -4772.96    0.00 -1788.04     2654     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 10500 lagda, 516 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -115.59 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -84.95 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
