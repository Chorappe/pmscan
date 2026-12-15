# pmscan-rapport

Uppdaterad 2026-12-15 03:29

```
PERIOD  2026-12-03 13:38  ->  2026-12-15 03:25   (420 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          75       46.6%   235.8%      4.01    64/75           820 min
ME_ALLA_JA    polymarket     108        8.1%   164.7%      2.13    70/108         1692 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          35     1165      311.49       30   -44.53 -11.2%        14         2.2
ME_ALLA_JA    polymarket      78     2143      167.78       27   -62.53  -7.0%        10         2.9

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
A     kalshi          76   8528      55     0.6%       77      5.84     0.70    0.11     6.43      180      180
A     polymarket      76  10624      83     0.8%      106      4.66     0.76    0.00     5.41      156      166
B     kalshi          76   4409    1885    42.8%    23422    773.27  -867.76   20.23  -114.72     2000     2000
B     polymarket      76   4370    1436    32.9%    17160    687.29  -972.91    0.00  -285.62     1642     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1500 lagda, 98 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -85.96 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -65.08 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -53.50 $  B polymarket  Iran full airspace closure by...? | January 31, 2027
```
