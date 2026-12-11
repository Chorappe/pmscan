# pmscan-rapport

Uppdaterad 2026-12-11 12:36

```
PERIOD  2026-12-03 13:38  ->  2026-12-11 12:32   (304 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          51       53.8%   223.2%      4.40    45/51           781 min
ME_ALLA_JA    polymarket      94        9.3%   155.9%      2.52    66/94          2000 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          24      428      163.09       21    21.41   6.8%         9         2.0
ME_ALLA_JA    polymarket      71     1819      158.36       20   -57.98  -8.1%         8         1.5

Totalt avgjort: P&L -36.57 $ på 1026 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer
    -25.34 $  ME_ALLA_JA   Short Course Worlds 2026: Men's 50m Freestyle Winner  https://polymarket.com/event/short-course-worlds-2026-mens-50m-freestyle-winner

6 öppna affärer har passerat stängningstid men väntar på avgörande (120 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          18   1842       8     0.4%       18      0.95    -1.51    0.00    -0.56       29       29
A     polymarket      18   2329      26     1.1%       39      1.69    -0.45    0.00     1.24       57       57
B     kalshi          18   1015     450    44.3%     5616    215.51  -223.56    4.04   -12.09      901      901
B     polymarket      18   1010     428    42.4%     5228    230.31  -413.39    0.00  -183.08     1201     1201
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 340 lagda, 30 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -31.13 $  B polymarket  W15 Hamilton: Kayo Nishimura vs Ava Beck | W15 Hamilton: Kayo Nishimura vs Ava Beck
    -28.00 $  B polymarket  Next Vice President of Indonesia? | Sugiono
    -27.03 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -25.77 $  B polymarket  Kai Cenat finishes Marvel movie marathon by...? | December 11 (11:59 PM ET)
    -23.40 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
