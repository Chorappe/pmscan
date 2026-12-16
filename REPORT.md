# pmscan-rapport

Uppdaterad 2026-12-16 22:45

```
PERIOD  2026-12-03 13:38  ->  2026-12-16 22:40   (498 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          86       41.2%   234.6%      5.95    73/86           829 min
ME_ALLA_JA    polymarket     122        7.9%   164.7%      2.13    76/122         1210 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          35     1150      257.53       40  -194.28 -27.9%        19         2.9
ME_ALLA_JA    polymarket      87     2319      176.21       28   -60.09  -6.3%        10         2.9

Totalt avgjort: P&L -254.37 $ på 1647 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (86 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         115  14065      65     0.5%       94      6.98    -3.69    0.11     3.19      199      199
A     polymarket     115  15970     109     0.7%      131      6.10    -4.77    0.00     1.33      197      197
B     kalshi         115   6733    2829    42.0%    36247   1167.13  -961.08   23.75   182.30     2346     2346
B     polymarket     115   6617    1959    29.6%    22730    898.17 -1370.80    0.00  -472.63     2015     2085
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 2280 lagda, 130 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -71.60 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -68.08 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -67.82 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
```
