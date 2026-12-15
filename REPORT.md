# pmscan-rapport

Uppdaterad 2026-12-15 01:46

```
PERIOD  2026-12-03 13:38  ->  2026-12-15 01:42   (418 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          74       46.8%   235.8%      3.90    63/74           829 min
ME_ALLA_JA    polymarket     107        8.3%   164.7%      2.14    70/107         1705 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1081      299.56       30   -44.53 -11.2%        14         2.2
ME_ALLA_JA    polymarket      77     2117      167.48       27   -62.53  -7.0%        10         2.9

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
A     kalshi          75   8396      55     0.7%       77      5.84     0.77    0.11     6.49      180      180
A     polymarket      75  10487      83     0.8%      106      4.66     0.80    0.00     5.46      156      166
B     kalshi          75   4350    1857    42.7%    22999    759.99  -854.90   20.23  -115.14     1959     1987
B     polymarket      75   4312    1418    32.9%    16960    682.38  -983.15    0.00  -300.77     1698     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1480 lagda, 98 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -85.96 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -66.09 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -53.50 $  B polymarket  Iran full airspace closure by...? | January 31, 2027
```
