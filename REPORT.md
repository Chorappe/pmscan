# pmscan-rapport

Uppdaterad 2026-12-24 00:30

```
PERIOD  2026-12-03 13:38  ->  2026-12-24 00:25   (912 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         123       38.9%   199.4%      5.90   103/123          976 min
ME_ALLA_JA    polymarket     174        8.6%   196.3%      1.87   115/174         1557 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          42     1793      712.52       64  -253.28 -17.8%        30         3.9
ME_ALLA_JA    polymarket     114     3000      201.02       35   -98.62  -8.8%        14         3.9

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
A     kalshi         321  44661     107     0.2%      126     10.00   -10.01    0.11    -0.13      249      265
A     polymarket     321  41932     263     0.6%      438     15.16   -59.83    0.00   -44.67      415      437
B     kalshi         321  18570    6106    32.9%    76718   2192.73 -1927.33   44.12   221.27     2841     3613
B     polymarket     321  18473    4447    24.1%    50628   2035.17 -3085.87    0.00 -1050.70     2094     2824
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 6400 lagda, 282 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -78.64 $  B kalshi      New York J vs Arizona: Receptions | Harrison Wallace III: 5+
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -77.27 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
```
