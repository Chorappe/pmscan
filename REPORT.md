# pmscan-rapport

Uppdaterad 2026-12-24 04:36

```
PERIOD  2026-12-03 13:38  ->  2026-12-24 04:31   (920 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         124       37.0%   199.4%      5.25   104/124          959 min
ME_ALLA_JA    polymarket     175        8.6%   196.3%      1.86   115/175         1602 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          41     1790      712.15       65  -256.91 -18.0%        31         3.8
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
A     kalshi         325  45243     108     0.2%      130     10.16   -10.35    0.11    -0.30      249      265
A     polymarket     325  42412     276     0.7%      465     16.43   -58.51    0.00   -42.08      458      458
B     kalshi         325  18799    6178    32.9%    77374   2213.85 -1941.29   44.12   228.44     2811     3613
B     polymarket     325  18700    4493    24.0%    51050   2049.98 -3139.12    0.00 -1089.15     2197     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 6480 lagda, 294 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -89.00 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
```
