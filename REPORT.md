# pmscan-rapport

Uppdaterad 2026-12-28 14:47

```
PERIOD  2026-12-03 13:38  ->  2026-12-28 14:41   (1180 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         139       34.8%   183.0%      4.99   116/139          943 min
ME_ALLA_JA    polymarket     191        8.6%   203.5%      1.74   124/191         1776 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          42     1872      713.09       78  -209.18 -11.8%        34         3.5
ME_ALLA_JA    polymarket     115     2997      204.68       38   -96.45  -8.3%        14         4.3

Totalt avgjort: P&L -305.63 $ på 2940 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -42.81 $  ME_ALLA_JA   #2 Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal2

5 öppna affärer har passerat stängningstid men väntar på avgörande (126 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         455  64067     126     0.2%      154     11.71   -11.39    0.11     0.21      282      282
A     polymarket     455  58841     439     0.7%      762     27.00  -120.06    0.00   -93.06      598      648
B     kalshi         455  26216    8061    30.7%    96688   2783.53 -2274.51   59.79   449.23     3179     3613
B     polymarket     455  26185    6072    23.2%    68426   2628.28 -4240.37    0.00 -1612.09     2514     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 9080 lagda, 451 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.70 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -89.78 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -81.58 $  B polymarket  "The Hunger Games: Sunrise on the Reaping" total domestic gross by December 31? | 320-340M
```
