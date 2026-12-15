# pmscan-rapport

Uppdaterad 2026-12-15 14:38

```
PERIOD  2026-12-03 13:38  ->  2026-12-15 14:34   (432 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          75       46.6%   235.8%      4.01    64/75           838 min
ME_ALLA_JA    polymarket     108        8.1%   164.7%      2.27    70/108         1692 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          32     1062      211.45       33  -143.49 -28.6%        17         2.1
ME_ALLA_JA    polymarket      78     2143      167.78       27   -62.53  -7.0%        10         2.9

Totalt avgjort: P&L -206.02 $ på 1394 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer

12 öppna affärer har passerat stängningstid men väntar på avgörande (281 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          82   9296      58     0.6%       81      6.24     0.31    0.11     6.44      192      192
A     polymarket      82  11461      86     0.8%      109      4.70    -0.21    0.00     4.49      160      166
B     kalshi          82   4764    2080    43.7%    26168    854.89  -875.17   20.23   -40.51     1884     2000
B     polymarket      82   4720    1540    32.6%    18258    729.46 -1101.20    0.00  -371.74     1771     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1620 lagda, 103 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -91.86 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -68.50 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -53.38 $  B polymarket  Iran full airspace closure by...? | January 31, 2027
```
