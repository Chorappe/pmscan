# pmscan-rapport

Uppdaterad 2026-12-12 10:03

```
PERIOD  2026-12-03 13:38  ->  2026-12-12 09:59   (332 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          61       49.7%   223.2%      3.03    52/61           806 min
ME_ALLA_JA    polymarket      98        8.9%   155.4%      2.27    67/98          1931 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          32      905      199.59       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      75     1952      160.93       20   -57.98  -8.1%         8         1.5

Totalt avgjort: P&L -38.28 $ på 1028 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

6 öppna affärer har passerat stängningstid men väntar på avgörande (120 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          32   3396      23     0.7%       32      2.57    -0.56    0.11     1.90       94       94
A     polymarket      32   4313      48     1.1%       67      3.09    -4.16    0.00    -1.06      102      102
B     kalshi          32   1841     835    45.4%    10060    386.50  -490.91    8.36  -112.77     1155     1224
B     polymarket      32   1842     712    38.7%     8871    371.39  -516.10    0.00  -144.72     1499     1552
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 620 lagda, 51 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -38.59 $  B kalshi      Number of Honey Deuces sold at the US Open | Above 650,000 units
    -33.49 $  B polymarket  Kai Cenat finishes Marvel movie marathon by...? | December 11 (11:59 PM ET)
    -33.45 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -31.13 $  B polymarket  W15 Hamilton: Kayo Nishimura vs Ava Beck | W15 Hamilton: Kayo Nishimura vs Ava Beck
```
