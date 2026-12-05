# E-handel – Snabbrapport och GitHub-samarbete

## Om projektet

Det här projektet är en gruppuppgift där vi analyserar försäljningsdata från en fiktiv e-handel. Syftet är att förstå försäljningen bättre och ta fram rekommendationer inför nästa kampanj.

## Dataset

Vi använder filen `data/ecommerce_sales.csv`.

Datasetet innehåller följande kolumner:

- `order_id` – Ordernummer
- `date` – Beställningsdatum
- `city` – Stad
- `category` – Produktkategori
- `price` – Produktpris
- `units` – Antal sålda enheter
- `revenue` – Intäkt

## Analys

Projektet undersöker:

- Total omsättning och antal sålda enheter.
- Genomsnittligt ordervärde (AOV).
- Intäkter per kategori och stad.
- Försäljning över tid.
- De tre kategorierna med störst intäkt.
- Eventuella avvikande värden.

## Installation

Öppna projektmappen i VS Code och skapa en virtuell Python-miljö.

Installera projektets bibliotek med:

```powershell
python -m pip install -r requirements.txt
```

Under utvecklingen har Python 3.14.7 och Python 3.12.10 använts. Gruppens gemensamma Python-version ska fastställas och testas innan inlämning.

## Kör rapporten

Den gemensamma slutrapporten ska finnas i `notebooks/report.ipynb`.

Öppna notebooken i VS Code, välj projektets Python-miljö och kör samtliga celler med Restart Kernel & Run All.

## Tester

Projektets beräkningsfunktioner kan testas med:

```powershell
python -m unittest discover -s tests -v
```

## Gruppmedlemmar

| Namn | Ansvarsområde |
|---|---|
| Claudia Ramos | Datakontroll, nyckeltal, funktioner och tester |
| Daniel Wardzynski | Beräkningsfunktioner och dokumentation |
| Daniel Bergqvist | Visualiseringar |
| Teimor Alexander Mullazadeh | Toppkategorier och analys av avvikelser |

Ansvarsfördelningen bekräftas gemensamt innan inlämning.

---