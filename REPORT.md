# pmscan-rapport

Uppdaterad 2026-12-04 04:45

```
PERIOD  2026-12-03 13:38  ->  2026-12-04 04:43   (18 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          11      133.1%   220.5%      8.69    10/11           904 min
ME_ALLA_JA    polymarket      43       13.6%   102.6%      1.92    34/43           904 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster  årstakt
ME_ALLA_JA    kalshi          11      237      193.46        0     0.00   0.0%         0       0%
ME_ALLA_JA    polymarket      41      744      112.65        1  -104.27-100.0%         1  -36500%

Totalt avgjort: P&L -104.27 $ på 104 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer

3 öppna affärer har passerat stängningstid men väntar på avgörande (39 $). Kör: python run.py settle
```
