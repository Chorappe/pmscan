# pmscan-rapport

Uppdaterad 2026-12-18 03:37

```
PERIOD  2026-12-03 13:38  ->  2026-12-18 03:32   (570 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          90       43.4%   222.5%      5.95    78/90          1135 min
ME_ALLA_JA    polymarket     134        7.9%   191.7%      1.94    81/134          902 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          38     1245      424.11       40  -194.28 -27.9%        19         2.9
ME_ALLA_JA    polymarket      94     2518      169.87       30   -81.99  -8.4%        12         3.6

Totalt avgjort: P&L -276.27 $ på 1669 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal

5 öppna affärer har passerat stängningstid men väntar på avgörande (148 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         151  19441      86     0.4%      108      8.10    -9.94    0.11    -1.94      249      249
A     polymarket     151  20693     141     0.7%      210      8.16    -1.59    0.00     6.57      247      247
B     kalshi         151   8853    3553    40.1%    46717   1389.54  -978.65   30.42   380.47     2991     2991
B     polymarket     151   8676    2432    28.0%    28160   1140.26 -1649.88    0.00  -509.61     2181     2203
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 3000 lagda, 166 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -75.92 $  B kalshi      Will California start laying high-speed rail track? | Before Jan 1, 2027
    -73.28 $  B kalshi      Avengers: Doomsday Cast | Gwyneth Paltrow as Pepper Potts?
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
```
