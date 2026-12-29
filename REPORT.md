# pmscan-rapport

Uppdaterad 2026-12-29 05:08

```
PERIOD  2026-12-03 13:38  ->  2026-12-29 05:03   (1208 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         140       34.1%   183.0%      5.09   117/140          929 min
ME_ALLA_JA    polymarket     193        8.6%   211.6%      1.84   127/193         1776 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          43     1965      720.05       78  -209.18 -11.8%        34         3.5
ME_ALLA_JA    polymarket     115     2998      207.24       40   -96.88  -8.3%        15         4.6

Totalt avgjort: P&L -306.06 $ på 2948 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

11 öppna affärer har passerat stängningstid men väntar på avgörande (318 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         469  66076     126     0.2%      154     11.71   -14.85    0.11    -3.25      278      282
A     polymarket     469  60543     454     0.7%      797     27.79  -144.64    0.00  -116.85      546      648
B     kalshi         469  27008    8309    30.8%    99236   2848.76 -2213.85   62.13   572.78     2895     3613
B     polymarket     469  27005    6240    23.1%    70328   2677.73 -4068.80    0.00 -1391.07     2648     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 9360 lagda, 463 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -112.87 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -85.10 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
