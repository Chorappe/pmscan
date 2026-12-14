# pmscan-rapport

Uppdaterad 2026-12-14 22:44

```
PERIOD  2026-12-03 13:38  ->  2026-12-14 22:40   (414 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          74       46.8%   235.8%      3.90    63/74           829 min
ME_ALLA_JA    polymarket     106        8.7%   175.6%      2.27    70/106         1801 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1081      299.56       30   -44.53 -11.2%        14         2.2
ME_ALLA_JA    polymarket      76     2092      167.23       27   -62.53  -7.0%        10         2.9

Totalt avgjort: P&L -107.06 $ på 1291 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer

5 öppna affärer har passerat stängningstid men väntar på avgörande (86 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          73   8146      55     0.7%       77      5.84     0.84    0.11     6.57      180      180
A     polymarket      73  10213      82     0.8%      104      4.66     2.08    0.00     6.73      162      166
B     kalshi          73   4235    1807    42.7%    22292    736.86  -870.98   19.80  -153.92     1862     1862
B     polymarket      73   4194    1385    33.0%    16601    670.57 -1071.73    0.00  -401.15     1836     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1440 lagda, 97 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -70.71 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -61.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -54.39 $  B polymarket  Iran full airspace closure by...? | January 31, 2027
```
