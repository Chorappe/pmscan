# pmscan-rapport

Uppdaterad 2027-01-02 08:29

```
PERIOD  2026-12-03 13:38  ->  2027-01-02 08:23   (1422 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         180       35.1%   483.5%      7.33   151/180          872 min
ME_ALLA_JA    polymarket     214        8.8%   208.7%      1.84   142/214         1892 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          55     2747     3395.28      105  -821.60 -29.5%        52         5.4
ME_ALLA_JA    polymarket     115     2999      210.68       50   -99.64  -7.3%        18         7.3

Totalt avgjort: P&L -921.25 $ på 4157 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -106.06 $  ME_ALLA_JA   Who will be the next CEO of FaZe Media, Inc?  https://kalshi.com/markets/kxnewrolefaze
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader

8 öppna affärer har passerat stängningstid men väntar på avgörande (226 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         576  81153     166     0.2%      206     14.83   -19.39    0.11    -4.67      260      322
A     polymarket     576  74390     582     0.8%      985     34.00  -129.28    0.00   -95.28      538      648
B     kalshi         576  33069    9742    29.5%   115321   3318.60 -2875.76   70.98   371.86     2893     3613
B     polymarket     576  33165    7901    23.8%    89612   3329.63 -5591.71    0.00 -2262.08     2169     3166
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 11500 lagda, 599 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -127.81 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -97.27 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
```
