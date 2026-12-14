# pmscan-rapport

Uppdaterad 2026-12-14 15:27

```
PERIOD  2026-12-03 13:38  ->  2026-12-14 15:23   (404 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          72       44.7%   235.8%      3.41    61/72           890 min
ME_ALLA_JA    polymarket     105        9.0%   164.7%      2.40    70/105         1897 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          34     1081      299.01       29   -42.10 -10.6%        13         2.0
ME_ALLA_JA    polymarket      75     2087      166.93       27   -62.53  -7.0%        10         2.9

Totalt avgjort: P&L -104.63 $ på 1288 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer

5 öppna affärer har passerat stängningstid men väntar på avgörande (86 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          68   7552      54     0.7%       73      5.73     0.37    0.11     5.99      176      176
A     polymarket      68   9527      78     0.8%       97      4.41    -0.90    0.00     3.51      155      155
B     kalshi          68   3943    1685    42.7%    20623    685.37  -822.27   19.32  -156.22     1758     1797
B     polymarket      68   3906    1297    33.2%    15646    632.28  -928.26    0.00  -295.97     1985     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1340 lagda, 92 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -45.09 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
```
