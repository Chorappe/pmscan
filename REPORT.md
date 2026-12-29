# pmscan-rapport

Uppdaterad 2026-12-29 17:32

```
PERIOD  2026-12-03 13:38  ->  2026-12-29 17:26   (1232 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         145       35.1%   199.4%      5.90   122/145          874 min
ME_ALLA_JA    polymarket     198        8.8%   208.7%      1.83   131/198         1837 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          47     2049      796.50       79  -208.63 -11.7%        34         3.6
ME_ALLA_JA    polymarket     115     2998      207.24       40   -96.88  -8.3%        15         4.6

Totalt avgjort: P&L -305.51 $ på 2951 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

10 öppna affärer har passerat stängningstid men väntar på avgörande (315 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         481  67827     127     0.2%      154     11.75   -13.92    0.11    -2.28      277      282
A     polymarket     481  62027     469     0.8%      819     28.55  -152.34    0.00  -123.79      534      648
B     kalshi         481  27666    8478    30.6%   101145   2908.82 -2165.40   65.05   678.36     2876     3613
B     polymarket     481  27706    6418    23.2%    72241   2737.05 -4239.99    0.00 -1502.94     2759     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 9600 lagda, 472 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -115.00 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -84.64 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
