# pmscan-rapport

Uppdaterad 2026-12-14 21:23

```
PERIOD  2026-12-03 13:38  ->  2026-12-14 21:19   (412 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          74       44.7%   235.8%      3.41    63/74           829 min
ME_ALLA_JA    polymarket     105        9.0%   175.6%      2.40    70/105         1897 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1081      299.56       30   -44.53 -11.2%        14         2.2
ME_ALLA_JA    polymarket      75     2087      166.93       27   -62.53  -7.0%        10         2.9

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
A     kalshi          72   8031      55     0.7%       77      5.84     0.90    0.11     6.63      180      180
A     polymarket      72  10079      81     0.8%      103      4.64     3.10    0.00     7.74      166      166
B     kalshi          72   4177    1783    42.7%    21993    722.90  -852.39   19.64  -149.12     1811     1817
B     polymarket      72   4136    1370    33.1%    16446    665.77  -979.32    0.00  -313.55     1944     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1420 lagda, 96 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -61.56 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -57.99 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
```
