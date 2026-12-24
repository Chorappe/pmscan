# pmscan-rapport

Uppdaterad 2026-12-24 22:32

```
PERIOD  2026-12-03 13:38  ->  2026-12-24 22:27   (960 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         129       35.1%   183.3%      5.18   108/129          943 min
ME_ALLA_JA    polymarket     177        8.6%   191.7%      1.88   115/177         1764 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          46     1893      730.85       65  -256.91 -18.0%        31         3.8
ME_ALLA_JA    polymarket     115     2998      205.49       36   -97.89  -8.5%        14         4.0

Totalt avgjort: P&L -354.80 $ på 2574 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

4 öppna affärer har passerat stängningstid men väntar på avgörande (123 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         345  48013     112     0.2%      134     10.58    -9.84    0.11     0.63      258      265
A     polymarket     345  44860     307     0.7%      525     18.92   -79.29    0.00   -60.37      463      465
B     kalshi         345  19936    6490    32.6%    80617   2324.11 -2022.12   44.94   257.04     2967     3613
B     polymarket     345  19848    4713    23.7%    53288   2138.58 -3417.97    0.00 -1279.39     2214     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 6880 lagda, 326 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -85.34 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
```
