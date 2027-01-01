# pmscan-rapport

Uppdaterad 2027-01-01 08:05

```
PERIOD  2026-12-03 13:38  ->  2027-01-01 08:00   (1366 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         172       37.0%   343.7%      6.26   145/172          946 min
ME_ALLA_JA    polymarket     211        9.0%   208.7%      1.86   140/211         1887 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          52     2664     3557.31      101  -694.29 -26.5%        50         5.1
ME_ALLA_JA    polymarket     112     2988      204.51       46  -101.18  -8.4%        17         6.0

Totalt avgjort: P&L -795.47 $ på 3827 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -106.06 $  ME_ALLA_JA   Who will be the next CEO of FaZe Media, Inc?  https://kalshi.com/markets/kxnewrolefaze
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader

9 öppna affärer har passerat stängningstid men väntar på avgörande (248 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         548  77166     157     0.2%      181     14.04   -15.57    0.11    -1.64      245      322
A     polymarket     548  70935     544     0.8%      932     32.12  -123.25    0.00   -91.13      457      648
B     kalshi         548  31447    9419    30.0%   111452   3204.90 -2596.76   70.25   537.89     2769     3613
B     polymarket     548  31547    7386    23.4%    83878   3097.52 -4829.12    0.00 -1731.61     2556     3166
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 10940 lagda, 558 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -127.81 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -86.33 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
