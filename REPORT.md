# pmscan-rapport

Uppdaterad 2026-12-14 04:31

```
PERIOD  2026-12-03 13:38  ->  2026-12-14 04:27   (394 skanningar, 0 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi          69       47.1%   223.2%      4.01    59/69           936 min
ME_ALLA_JA    polymarket     103        9.2%   164.7%      2.40    69/103         1897 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          33      993      295.71       27   -43.40 -11.2%        13         1.9
ME_ALLA_JA    polymarket      75     2001      164.59       25   -63.44  -7.5%        10         2.6

Totalt avgjort: P&L -106.84 $ på 1237 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader
    -33.12 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -27.95 $  ME_ALLA_JA   49ers vs. Giants - First Touchdown Scorer  https://polymarket.com/event/nfl-sf-nyg-2026-12-06-first-td-scorer
    -27.95 $  ME_ALLA_JA   Lions vs. Falcons - First Touchdown Scorer  https://polymarket.com/event/nfl-det-atl-2026-12-06-first-td-scorer

9 öppna affärer har passerat stängningstid men väntar på avgörande (136 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi          63   6952      49     0.7%       69      5.26     0.18    0.11     5.33      161      166
A     polymarket      63   8817      72     0.8%       91      4.15     3.42    0.00     7.57      144      144
B     kalshi          63   3647    1560    42.8%    19051    633.27  -694.03   18.84   -79.59     1560     1705
B     polymarket      63   3624    1202    33.2%    14461    591.91  -942.75    0.00  -350.84     1993     2040
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 1240 lagda, 85 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
    -77.88 $  B kalshi      Doak Walker Award Winner | Aiden Flora
    -64.72 $  B polymarket  Women's Test: South Africa Women vs India Women | Draw
    -49.43 $  B kalshi      When will the next government funding bill become law? | Before Dec 12, 2026
    -44.87 $  B polymarket  Women's Test: South Africa Women vs India Women | India Women
    -41.38 $  B kalshi      Future: Highest daily view count (December 7, 2026 - December 13, 2026) | Above 7M
```
