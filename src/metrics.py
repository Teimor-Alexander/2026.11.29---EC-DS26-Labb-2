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

import numpy as np
import pandas as pd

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