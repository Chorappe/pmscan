# pmscan-rapport

Uppdaterad 2026-12-12 15:14

```
PERIOD  2026-12-03 13:38  ->  2026-12-12 15:10   (340 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          62       50.2%   223.2%      3.41    53/62           801 min
ME_ALLA_JA    polymarket      99        9.2%   155.9%      2.14    67/99          1897 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          33      999      296.65       22    19.70   6.3%        10         2.1
ME_ALLA_JA    polymarket      76     1957      161.19       20   -57.98  -8.1%         8         1.5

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
A     kalshi          36   3853      23     0.6%       32      2.57    -0.52    0.11     1.94       94       94
A     polymarket      36   4891      53     1.1%       70      3.42    -3.38    0.00     0.04      115      115
B     kalshi          36   2072     907    43.8%    10776    409.30  -504.20    9.36  -104.26     1290     1290
B     polymarket      36   2080     777    37.4%     9627    403.45  -597.07    0.00  -193.61     1780     1780
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 700 lagda, 54 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -39.15 $  B kalshi      Number of Honey Deuces sold at the US Open | Above 650,000 units
    -38.05 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -31.13 $  B polymarket  W15 Hamilton: Kayo Nishimura vs Ava Beck | W15 Hamilton: Kayo Nishimura vs Ava Beck
    -29.25 $  B polymarket  Gemini Krypton released by...? | December 31
```
