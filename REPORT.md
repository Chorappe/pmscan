# pmscan-rapport

Uppdaterad 2026-12-11 00:19

```
PERIOD  2026-12-03 13:38  ->  2026-12-11 00:15   (290 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          47       53.8%   223.2%     10.49    41/47           838 min
ME_ALLA_JA    polymarket      92        9.1%   155.9%      2.64    63/92          1856 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          20      414      160.21       21    21.41   6.8%         9         2.0
ME_ALLA_JA    polymarket      71     1793      159.92       18   -56.25  -8.1%         7         1.1

Totalt avgjort: P&L -34.84 $ på 1004 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

6 öppna affärer har passerat stängningstid men väntar på avgörande (120 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          11   1115       4     0.4%        8      0.44    -1.17    0.00    -0.74       14       14
A     polymarket      11   1366      19     1.4%       32      1.22    -1.61    0.00    -0.40       41       41
B     kalshi          11    599     263    43.9%     3322    128.09  -114.19    2.83    11.07      607      607
B     polymarket      11    599     240    40.1%     2935    138.67  -189.25    0.00   -50.58      714      714
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 200 lagda, 19 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -19.60 $  B polymarket  M15 San Diego, CA: Alan Fernando Rubio Fierros vs Olaf Pieczkowski | M15 San Diego, CA: Al
    -16.65 $  B polymarket  W15 Antalya: Diana-Ioana Simionescu vs Shiho Tsujioka | W15 Antalya: Diana-Ioana Simionesc
    -13.61 $  B kalshi      CPI in December | Above 0.0%
    -11.88 $  B kalshi      NIP vs. G2: Total Maps | Over 2.5 maps
    -11.47 $  B polymarket  Highest temperature in Helsinki on December 11? | 0°C
```
