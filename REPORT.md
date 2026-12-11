# pmscan-rapport

Uppdaterad 2026-12-11 14:29

```
PERIOD  2026-12-03 13:38  ->  2026-12-11 14:25   (306 skanningar, 0 med fel)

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
A     kalshi          19   1946       8     0.4%       18      0.95    -1.48    0.00    -0.53       29       29
A     polymarket      19   2479      30     1.2%       43      1.98     0.07    0.00     2.04       66       66
B     kalshi          19   1074     482    44.9%     5908    225.91  -206.36    4.38    15.17      982      982
B     polymarket      19   1070     455    42.5%     5527    241.82  -384.87    0.00  -143.06     1288     1288
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 360 lagda, 33 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -31.13 $  B polymarket  W15 Hamilton: Kayo Nishimura vs Ava Beck | W15 Hamilton: Kayo Nishimura vs Ava Beck
    -28.00 $  B polymarket  Next Vice President of Indonesia? | Sugiono
    -25.21 $  B polymarket  Kai Cenat finishes Marvel movie marathon by...? | December 11 (11:59 PM ET)
    -22.62 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -19.77 $  B polymarket  Tesla and SpaceX merger officially announced by...? | February 28, 2027
```
