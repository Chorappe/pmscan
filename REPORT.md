# pmscan-rapport

Uppdaterad 2027-01-01 06:51

```
PERIOD  2026-12-03 13:38  ->  2027-01-01 06:46   (1364 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         172       37.0%   343.7%      6.26   145/172          946 min
ME_ALLA_JA    polymarket     211        9.0%   208.7%      1.86   140/211         1887 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          53     2668     3563.59      100  -689.57 -26.4%        49         4.9
ME_ALLA_JA    polymarket     114     2994      209.97       44   -95.64  -7.9%        15         5.0

Totalt avgjort: P&L -785.21 $ på 3817 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -106.06 $  ME_ALLA_JA   Who will be the next CEO of FaZe Media, Inc?  https://kalshi.com/markets/kxnewrolefaze
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -90.97 $  ME_ALLA_JA   Philadelphia vs Sacramento: Points Leader  https://kalshi.com/markets/kxnbaptsleader

11 öppna affärer har passerat stängningstid men väntar på avgörande (253 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         547  77018     157     0.2%      181     14.04   -15.36    0.11    -1.43      245      322
A     polymarket     547  70807     543     0.8%      930     32.10  -123.51    0.00   -91.41      455      648
B     kalshi         547  31390    9410    30.0%   111326   3199.81 -2583.49   70.12   546.20     2776     3613
B     polymarket     547  31491    7370    23.4%    83729   3093.66 -4804.45    0.00 -1710.79     2672     3166
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 10920 lagda, 557 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -125.67 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -86.33 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
