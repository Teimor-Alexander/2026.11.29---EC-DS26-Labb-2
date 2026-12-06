import numpy as np
import pandas as pd


def _validate_data(data, required_columns, numeric_columns=()):
    """Kontrollerar att datasetet innehåller giltiga värden."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Data måste vara en Pandas DataFrame.")

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Saknade kolumner: {missing_columns}"
        )

    if data[list(required_columns)].isna().any().any():
        raise ValueError(
            "Obligatoriska kolumner innehåller saknade värden."
        )

    for column in numeric_columns:
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise ValueError(
                f"Kolumnen {column} måste innehålla numeriska värden."
            )

        if not np.isfinite(data[column].to_numpy(dtype=float)).all():
            raise ValueError(
                f"Kolumnen {column} innehåller oändliga värden."
            )
        
"""Funktioner för beräkning av nyckeltal inom e-handel."""

def compute_revenue(data):
    """Beräknar den totala intäkten."""
    _validate_data(data, ["revenue"], ["revenue"])
    return data["revenue"].sum()

def compute_units(data):
    """Beräknar totalt antal sålda enheter."""
    _validate_data(data, ["units"], ["units"])
    return data["units"].sum()

def compute_order_count(data):
    """Räknar antalet unika beställningar."""
    _validate_data(data, ["order_id"])
    return data["order_id"].nunique()

def compute_aov(data):
    """Beräknar genomsnittligt ordervärde."""
    _validate_data(
        data,
        ["order_id", "revenue"],
        ["revenue"]
    )

    number_of_orders = compute_order_count(data)

    if number_of_orders == 0:
        return 0.0

    return compute_revenue(data) / number_of_orders

def revenue_by_group(data, column):
    """Beräknar den totala intäkten för varje grupp."""

    _validate_data(data, [column, "revenue"], ["revenue"])

    return data.groupby(column)["revenue"].sum()

def compute_order_statistics(data):
    """Beräknar beskrivande statistik för ordervärden."""
    _validate_data(
        data,
        ["order_id", "revenue"],
        ["revenue"]
    )

    order_values = (
        data.groupby("order_id")["revenue"].sum()
    )

    return pd.Series({
        "Medelvärde": order_values.mean(),
        "Median": order_values.median(),
        "Standardavvikelse": order_values.std(),
        "Minsta ordervärde": order_values.min(),
        "Största ordervärde": order_values.max(),
        "Första kvartilen": order_values.quantile(0.25),
        "Tredje kvartilen": order_values.quantile(0.75)
    })

def total_units(dataframe):                 # Totalt antal sålda enheter
    units_column = dataframe["units"]               # ta ut kolumnen "units" (antal enheter per order)
    total = units_column.sum()                      # summera alla värden i kolumnen
    total = int(total)                              # gör om till ett vanligt heltal i Python
    return total                                    # skicka tillbaka resultatet

def average_order_value(dataframe):         # AOV: genomsnittligt ordervärde
    revenue_column = dataframe["revenue"]           # ta ut kolumnen "revenue" (intäkten för varje order)
    total = revenue_column.sum()                    # summera all intäkt
    order_column = dataframe["order_id"]            # ta ut kolumnen "order_id" (ordernummer)
    orders = order_column.nunique()                 # räkna antal unika ordrar
    aov = total / orders                            # dela intäkten på antal ordrar
    aov = float(aov)                                # gör om till ett vanligt Python-tal
    aov = round(aov, 2)                             # avrunda till 2 decimaler
    return aov                                      # skicka tillbaka resultatet

def revenue_per_category(dataframe):        # Intäkt per kategori
    groups = dataframe.groupby("category")          # dela upp raderna i grupper, en per kategori
    revenue = groups["revenue"].sum()               # summera intäkten i varje grupp
    revenue = revenue.sort_values(ascending=False)  # sortera, störst först
    revenue = revenue.round(2)                      # avrunda till 2 decimaler
    return revenue                                  # skicka tillbaka resultatet


def revenue_per_city(dataframe):            # Intäkt per stad
    groups = dataframe.groupby("city")              # dela upp raderna i grupper, en per stad
    revenue = groups["revenue"].sum()               # summera intäkten i varje grupp
    revenue = revenue.sort_values(ascending=False)  # sortera, störst först
    revenue = revenue.round(2)                      # avrunda till 2 decimaler
    return revenue                                  # skicka tillbaka resultatet


def top_categories(dataframe, n=3):          # De n kategorierna med störst intäkt
    groups = dataframe.groupby("category")          # dela upp raderna i en grupp per kategori
    revenue_column = groups["revenue"]              # ta ut kolumnen "revenue" i varje grupp
    total = revenue_column.sum()                    # summera intäkten i varje grupp
    total = total.sort_values(ascending=False)      # sortera, störst först
    total = total.round(2)                          # avrunda till 2 decimaler
    top = total.head(n)                             # ta de n första (standard: 3)
    return top                                      # skicka tillbaka resultatet
