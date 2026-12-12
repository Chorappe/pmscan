# pmscan-rapport

Uppdaterad 2026-12-12 20:13

```
PERIOD  2026-12-03 13:38  ->  2026-12-12 20:09   (348 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          62       51.0%   235.8%      3.41    53/62           829 min
ME_ALLA_JA    polymarket      99        9.2%   155.9%      2.14    67/99          1964 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          33      999      296.65       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      74     1847      155.29       22   -62.08  -7.5%         9         2.1

Totalt avgjort: P&L -42.38 $ på 1138 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

6 öppna affärer har passerat stängningstid men väntar på avgörande (120 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          40   4292      29     0.7%       43      3.34     0.82    0.11     4.04      114      114
A     polymarket      40   5486      56     1.0%       73      3.49    -4.24    0.00    -0.75      119      119
B     kalshi          40   2301    1012    44.0%    12177    449.43  -577.56   10.83  -138.97     1323     1363
B     polymarket      40   2312     838    36.2%    10532    432.15  -620.87    0.00  -188.72     1637     1780
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 780 lagda, 62 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
    -35.83 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -32.69 $  B polymarket  Gemini Krypton released by...? | December 31
```
