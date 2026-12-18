# pmscan-rapport

Uppdaterad 2026-12-18 09:56

```
PERIOD  2026-12-03 13:38  ->  2026-12-18 09:51   (584 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          91       42.9%   222.5%      5.99    79/91          1109 min
ME_ALLA_JA    polymarket     136        8.0%   191.8%      1.97    84/136          991 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          38     1348      431.38       41  -193.87 -27.8%        19         2.9
ME_ALLA_JA    polymarket      96     2550      172.75       30   -81.99  -8.4%        12         3.6

Totalt avgjort: P&L -275.86 $ på 1670 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         158  20477      90     0.4%      109      8.52   -10.51    0.11    -2.10      263      263
A     polymarket     158  21610     146     0.7%      222      8.57    -1.57    0.00     7.00      239      254
B     kalshi         158   9260    3674    39.7%    48313   1422.38 -1159.32   31.22   231.84     2968     3005
B     polymarket     158   9086    2517    27.7%    29049   1187.79 -1793.95    0.00  -606.16     2174     2268
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 3140 lagda, 171 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -72.44 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
