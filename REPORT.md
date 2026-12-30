# pmscan-rapport

Uppdaterad 2026-12-30 01:42

```
PERIOD  2026-12-03 13:38  ->  2026-12-30 01:37   (1252 skanningar, 2 med fel)

MÖJLIGHETER (unika, efter avgifter)
strategi      plats        antal  median ROI  p90 ROI  median $ klarar +1c  livslängd med.
ME_ALLA_JA    kalshi         155       42.9%   325.1%      6.13   132/155          784 min
ME_ALLA_JA    polymarket     200        8.6%   208.7%      1.78   132/200         1837 min
  livslängd = tid mellan första och sista skanning där möjligheten fanns. 0 min = sågs bara en gång (troligen borta innan du hinner agera).

PAPPERSAFFÄRER
strategi      plats        öppna   låst $ förv. vinst avgjorda    P&L $    ROI förluster snitt dagar
ME_ALLA_JA    kalshi          51     2466     2456.82       85  -354.51 -17.9%        38         3.8
ME_ALLA_JA    polymarket     115     2999      207.46       41   -96.62  -8.2%        15         4.6

Totalt avgjort: P&L -451.13 $ på 3155 $ insatt

STÖRSTA FÖRLUSTER (läs dessa noga, de visar var antagandena brister)
   -106.77 $  ME_ALLA_JA   Top Global Netflix Show this week?  https://kalshi.com/markets/kxnetflixrankshowglobal
   -104.27 $  ME_ALLA_JA   Chiefs vs. Rams - First Touchdown Scorer  https://polymarket.com/event/nfl-kc-la-2026-12-04-first-td-scorer
    -93.94 $  ME_ALLA_JA   F1 Action of the Year Award Winner  https://kalshi.com/markets/kxf1action
    -75.03 $  ME_ALLA_JA   Top Global Netflix Movie this week?  https://kalshi.com/markets/kxnetflixrankmovieglobal
    -45.40 $  ME_ALLA_JA   Los Angeles C vs San Antonio: Points Leader  https://kalshi.com/markets/kxnbaptsleader

6 öppna affärer har passerat stängningstid men väntar på avgörande (235 $). Avräkning körs automatiskt vid varje skanning.

MARKET MAKING (papper)  B = spreadhandel, A = inkonsekvenser via bud
strat plats        körn.    bud  fyllda fyllgrad   oms. $  spread $  lager $  avg. $    P&L $  expo nu expo max
A     kalshi         491  69257     133     0.2%      160     11.96   -13.29    0.11    -1.44      294      295
A     polymarket     491  63355     481     0.8%      833     29.04  -153.76    0.00  -124.71      428      648
B     kalshi         491  28236    8642    30.6%   102820   2951.90 -2239.01   67.03   645.85     2911     3613
B     polymarket     491  28295    6556    23.2%    73768   2788.27 -4328.44    0.00 -1540.17     2796     2895
  spread $ = vad vi tjänade mot mittpriset när buden fylldes. lager $ = vinst/förlust av att priset rörde sig medan vi satt med positionen
  (negativt = vi blev fyllda av folk som visste mer). P&L = spread + lager - avgifter, inkl. orealiserat till mittpris.

A-PAKET: 9800 lagda, 485 med minst ett ben fyllt, 0 med ALLA ben fyllda (garanterad vinst låst: 0.00 $). Delvis fyllda paket = riktad risk.

SÄMSTA MARKNADER (MM)
   -114.81 $  B polymarket  Will Russia enter Oleksiievo-Druzhkivka again by...? | December 31
    -98.16 $  B polymarket  Donald Trump # Truth Social posts December 8 - December 15, 2026? | 40-59
    -94.03 $  B kalshi      Dune: Part Three: Rotten Tomatoes score | Above 75
    -92.93 $  B kalshi      Mr. Irrelevant · Rotten Tomatoes score | Above 85
    -82.95 $  B polymarket  GPU rental prices (H200) end of December 2026? | $6.50+
```
