# pmscan: skanner för felprissättning + pappershandel

Läser marknadsdata från Kalshi och Polymarket, letar efter **interna inkonsekvenser**
och "köper" dem på papper. Inga konton och inga API-nycklar behövs. Koden lägger aldrig
några riktiga ordrar.

## Vad den letar efter

| Strategi | Idé | Risk |
|---|---|---|
| `ME_ALLA_NEJ` | Högst ett utfall kan bli JA, men JA-buden summerar till över 100 %. Köp NEJ på alla utfall. | Låg, om utfallen verkligen utesluter varandra. Benrisk: priserna kan röra sig innan alla ben är fyllda. |
| `TRAPPA` | "Över 90k" är billigare än "över 100k". Köp JA(90k) + NEJ(100k) och få alltid minst 1 $ tillbaka. | Låg. Läs ändå reglerna för hur marknaderna avgörs. |
| `ME_ALLA_JA` | JA på alla utfall kostar under 1 $. | **Hög.** Fungerar bara om listan är uttömmande. Annars kan alla utfall bli NEJ och hela insatsen går förlorad. Flaggas `OUTTOMMANDE_EJ_VERIFIERAT` och redovisas separat. |

Varje möjlighet bekräftas mot färska priser och orderböcker innan den loggas. Den räknas
**efter avgifter**: Kalshi `0.07 × C × p × (1−p)` gånger seriens multiplikator, avrundat
uppåt till hel cent, och Polymarket med marknadens egen avgiftssats.

## Installation

Kräver Python 3.10 eller senare.

```bash
cd pm_scanner
python -m pip install -r requirements.txt
python -m pytest -q          # 11 tester med syntetisk data, ska bli gröna
python run.py scan           # en skanning för att se att allt fungerar
```

## Köra en vecka

```bash
python run.py loop           # skannar var 5:e minut, Ctrl+C för att stoppa
```

Datorn måste vara vaken hela tiden:
- **Mac:** `caffeinate -i python3 run.py loop`
- **Windows:** ställ in strömsparläget så att datorn aldrig går i viloläge och kör i ett terminalfönster.
- **Bäst:** en billig VPS eller en Raspberry Pi: `nohup python3 run.py loop &`

Om loopen stoppas kan du starta den igen. Allt sparas i `pmscan.sqlite`.

## Utvärdera

```bash
python run.py settle         # kolla om öppna pappersaffärer har avgjorts
python run.py report         # sammanställning
python run.py report --csv   # + CSV-filer för Excel
```

Det här ska du titta på i rapporten:
1. **Antal och median-ROI per strategi.** Finns möjligheterna alls, och är de större än ~1–2 %?
2. **"klarar +1c".** Hur många är fortfarande lönsamma om varje ben blir 1 cent dyrare? Det är ett
   realistiskt mått på vad som händer när du själv försöker handla.
3. **Livslängd.** Om nästan allt har 0 min (sågs bara en gång) har andra bottar redan tagit
   möjligheterna. Då krävs snabbare skanning, och det är en annan typ av projekt.
4. **Låst kapital och årstakt.** 3 % på en marknad som stänger om 6 månader är sämre än det låter.
5. **Största förluster.** Varje förlust i en "garanterad" strategi visar ett antagande som inte
   höll. Läs marknadsreglerna för de fallen.

Möjligheter visas inte förrän de avgjorts, och många marknader stänger långt efter en vecka.
Rapporten visar därför både *förväntad* vinst på öppna affärer och *realiserad* P&L.

## Inställningar

Ändra i `pmscan/config.py` eller med `--set`, till exempel:

```bash
python run.py loop --set venues=kalshi --set min_roi=0.02 --set scan_interval_s=120
```

Viktigast: `min_roi`, `min_profit_usd`, `max_days_to_close`, `paper_max_stake_usd`,
`paper_slippage_per_leg` (sätt 0.01 för en mer pessimistisk pappershandel).

## Kända begränsningar (v0.1)
- Pappersfyll antas ske till bästa pris med storleken som finns på toppen av boken. Djupare
  nivåer i boken används inte.
- Polymarkets API håller på att byta format (V2). Koden läser både gamla och nya fältnamn,
  men om något ser konstigt ut, kör med `-v` och skicka loggen.
- Trappor detekteras bara på Kalshi, där tröskelvärdena finns som egna fält.
- Avgifter ändras ibland, senast för Polymarket i november 2026. Kontrollera mot plattformarnas dokumentation.
