# pmscan-rapport

Uppdaterad 2026-12-10 20:10

```
PERIOD  2026-12-03 13:38  ->  2026-12-10 20:06   (284 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          46       53.7%   235.8%     10.98    40/46           781 min
ME_ALLA_JA    polymarket      92        9.1%   155.9%      2.64    63/92          1801 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          20      414      160.21       20    22.69   7.3%         8         2.1
ME_ALLA_JA    polymarket      73     1850      161.20       16   -57.52  -9.1%         7         0.8

Totalt avgjort: P&L -34.83 $ på 946 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

7 öppna affärer har passerat stängningstid men väntar på avgörande (165 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi           8    796       4     0.5%        8      0.44    -0.68    0.00    -0.24       14       14
A     polymarket       8    972      16     1.6%       26      1.07    -1.22    0.00    -0.16       32       32
B     kalshi           8    420     175    41.7%     2279     81.24   -67.51    1.86    11.87      588      588
B     polymarket       8    420     167    39.8%     1979     90.20   -93.18    0.00    -2.98      491      491
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 140 lagda, 17 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -16.65 $  B polymarket  W15 Antalya: Diana-Ioana Simionescu vs Shiho Tsujioka | W15 Antalya: Diana-Ioana Simionesc
    -13.45 $  B polymarket  Highest temperature in Helsinki on December 11? | 0°C
    -12.84 $  B kalshi      CPI in December | Above 0.0%
    -11.88 $  B kalshi      NIP vs. G2: Total Maps | Over 2.5 maps
     -9.06 $  B polymarket  Russia x Ukraine any diplomatic meeting by...? | December 15
```
