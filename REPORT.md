# pmscan-rapport

Uppdaterad 2026-12-26 21:05

```
PERIOD  2026-12-03 13:38  ->  2026-12-26 20:59   (1078 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         135       35.1%   183.3%      5.18   113/135          976 min
ME_ALLA_JA    polymarket     185        8.7%   203.5%      1.84   122/185         1764 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          47     1955      755.07       69  -241.93 -15.6%        31         3.7
ME_ALLA_JA    polymarket     115     2999      205.48       37   -97.62  -8.4%        14         4.3

Totalt avgjort: P&L -339.55 $ på 2709 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

4 öppna affärer har passerat stängningstid men väntar på avgörande (123 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         404  56774     120     0.2%      144     11.27   -12.30    0.11    -1.14      269      270
A     polymarket     404  52357     383     0.7%      674     23.30   -92.89    0.00   -69.59      542      542
B     kalshi         404  23351    7323    31.4%    89205   2567.31 -2191.75   51.52   324.04     3134     3613
B     polymarket     404  23265    5421    23.3%    60703   2414.18 -3861.87    0.00 -1447.69     2412     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 8060 lagda, 397 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -104.53 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -89.78 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -84.95 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
