# pmscan-rapport

Uppdaterad 2026-12-23 02:33

```
PERIOD  2026-12-03 13:38  ->  2026-12-23 02:28   (864 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         113       39.6%   199.4%      5.90    96/113          781 min
ME_ALLA_JA    polymarket     167        8.6%   191.7%      1.92   108/167         1512 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          33     1510      667.22       64  -253.28 -17.8%        30         3.9
ME_ALLA_JA    polymarket     113     2990      200.68       35   -98.62  -8.8%        14         3.9

Totalt avgjort: P&L -351.90 $ på 2545 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         297  41139     104     0.3%      125      9.69    -9.29    0.11     0.29      242      265
A     polymarket     297  39075     248     0.6%      412     13.96   -49.17    0.00   -35.21      401      437
B     kalshi         297  17233    5737    33.3%    72998   2077.14 -1619.04   43.78   414.32     3068     3613
B     polymarket     297  17054    4155    24.4%    47348   1917.26 -2965.26    0.00 -1048.00     1812     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 5920 lagda, 266 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.66 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
```
