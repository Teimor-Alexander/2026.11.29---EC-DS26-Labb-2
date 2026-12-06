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

## Gruppmedlemmar och ansvarsområden

| Namn | Ansvarsområde |
|---|---|
| Claudia Ramos | Datahantering, nyckeltal, funktioner och tester |
| Daniel Wardzynski | Beräkningsfunktioner och dokumentation |
| Teimor Alexander Mullazadeh | Topp-3 kategorier, avvikelseanalys, visualiseringar och sammanställning av slutrapport |

Daniel Bergqvist ingick ursprungligen i gruppen men har inte bidragit med något arbetsunderlag till slutrapporten.
Trots kontaktförsök har ingen återkoppling mottagits. Teimor Alexander Mullazadeh har därför tagit över och genomfört visualiseringarna.

---
# Kodfunktioner för att beräkna nyckeltal – src/metrics.py
Ansvarig: Daniel W
Daniel-W använder Python version Python 3.12.10

Funktion                        -->         Returnerar 
compute_revenue(dataframe)                  Total omsättning (tal)
total_units(dataframe)          -->         Totalt antal sålda enheter (heltal)
average_order_value(dataframe)  -->         AOV – genomsnittligt ordervärde (tal)
revenue_per_category(dataframe) -->         Omsättning per kategori, störst först
revenue_per_city(dataframe)     -->         OMsättning per stad, störst först
top_categories(dataframe, n=3)  -->         De n kategorierna med störst omsättning (standard: topp 3)


# Så här används funktionerna i en notebook i foldern notebooks/

```python
import os
import sys
sys.path.append(os.path.abspath(".."))   # så att Python hittar src-mappen

import pandas
from src.metrics import (
    compute_revenue,
    total_units,
    average_order_value,
    revenue_per_category,
    revenue_per_city,
    top_categories,
)

dataframe = pandas.read_csv("../data/ecommerce_sales.csv")

compute_revenue(dataframe)       # 3502767.23
total_units(dataframe)           # 7463
average_order_value(dataframe)   # 1401.11
revenue_per_category(dataframe)  # category     Electronics    1364228.07, osv. 
revenue_per_city(dataframe)      # city         Stockholm      1227201.94, osv.
top_categories(dataframe, 3)     # category     Electronics    1364228.07, osv..
```

