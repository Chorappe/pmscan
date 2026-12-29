# pmscan-rapport

Uppdaterad 2026-12-29 10:02

```
PERIOD  2026-12-03 13:38  ->  2026-12-29 09:56   (1216 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         141       34.8%   183.0%      5.18   118/141          916 min
ME_ALLA_JA    polymarket     195        8.7%   212.6%      1.84   129/195         1776 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          44     1999      736.26       78  -209.18 -11.8%        34         3.5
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
A     kalshi         473  66676     127     0.2%      154     11.75   -14.80    0.11    -3.16      281      282
A     polymarket     473  61037     459     0.8%      802     27.97  -145.05    0.00  -117.08      516      648
B     kalshi         473  27230    8354    30.7%    99736   2864.14 -2233.33   62.29   568.52     2940     3613
B     polymarket     473  27236    6300    23.1%    71056   2700.82 -4114.65    0.00 -1413.83     2635     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 9440 lagda, 466 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -112.67 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -85.72 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
