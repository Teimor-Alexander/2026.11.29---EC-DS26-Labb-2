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

