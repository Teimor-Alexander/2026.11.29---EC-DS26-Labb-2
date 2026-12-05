
"""Funktioner för beräkning av nyckeltal inom e-handel."""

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
    """Beräknar AOV, med 0 som reservvärde vid tom data."""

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

"""Tester av beräkningsfunktionerna för e-handel."""

import unittest
import pandas as pd

from src.metrics import (
    compute_revenue,
    compute_units,
    compute_order_count,
    compute_aov,
    revenue_by_group,
    compute_order_statistics
)

class TestMetrics(unittest.TestCase):
    """Kontrollerar att beräkningsfunktionerna fungerar."""

    def setUp(self):
        """Skapar ett litet dataset inför varje test."""

        self.data = pd.DataFrame({
            "order_id": [1, 1, 2, 3],
            "category": ["A", "B", "A", "B"],
            "city": [
                "Stockholm",
                "Stockholm",
                "Malmö",
                "Göteborg"
            ],
            "units": [1, 2, 3, 4],
            "revenue": [100, 200, 300, 600]
        })

    def test_compute_revenue(self):
        self.assertEqual(
            compute_revenue(self.data), 1200
        )

    def test_compute_units(self):
        self.assertEqual(
            compute_units(self.data), 10
        )

    def test_compute_order_count(self):
        self.assertEqual(
            compute_order_count(self.data), 3
        )

    def test_compute_aov(self):
        self.assertAlmostEqual(
            compute_aov(self.data), 400
        )

    def test_revenue_by_category(self):
        result = revenue_by_group(
            self.data, "category"
        )

        self.assertEqual(result["A"], 400)
        self.assertEqual(result["B"], 800)

    def test_revenue_by_city(self):
        result = revenue_by_group(
            self.data, "city"
        )

        self.assertEqual(result["Stockholm"], 300)
        self.assertEqual(result["Malmö"], 300)
        self.assertEqual(result["Göteborg"], 600)

    def test_order_statistics(self):
        result = compute_order_statistics(self.data)

        self.assertAlmostEqual(
            result["Medelvärde"], 400
        )

        self.assertEqual(result["Median"], 300)

        self.assertEqual(
            result["Minsta ordervärde"], 300
        )

        self.assertEqual(
            result["Största ordervärde"], 600
        )

        self.assertAlmostEqual(
            result["Standardavvikelse"],
            173.2050807569
        )

        self.assertEqual(
            result["Första kvartilen"], 300
        )

        self.assertEqual(
            result["Tredje kvartilen"], 450
        )

    def test_invalid_data_type(self):
        with self.assertRaises(TypeError):
            compute_revenue([100, 200, 300])

    def test_missing_column(self):
        invalid_data = self.data.drop(
            columns=["revenue"]
        )

        with self.assertRaises(ValueError):
            compute_revenue(invalid_data)

    def test_invalid_numeric_values(self):
        invalid_data = self.data.copy()

        invalid_data["revenue"] = [
            "fel", "200", "300", "600"
        ]

        with self.assertRaises(ValueError):
            compute_revenue(invalid_data)

    def test_missing_values(self):
        invalid_data = self.data.copy()

        invalid_data.loc[0, "revenue"] = float("nan")

        with self.assertRaises(ValueError):
            compute_revenue(invalid_data)

    def test_infinite_values(self):
        invalid_data = self.data.copy()

        invalid_data["revenue"] = (
            invalid_data["revenue"].astype(float)
        )

        invalid_data.loc[0, "revenue"] = float("inf")

        with self.assertRaises(ValueError):
            compute_revenue(invalid_data)

    def test_empty_dataset(self):
        empty_data = self.data.iloc[0:0].copy()

        self.assertEqual(
            compute_revenue(empty_data), 0
        )

        self.assertEqual(
            compute_units(empty_data), 0
        )

        self.assertEqual(
            compute_order_count(empty_data), 0
        )

        self.assertEqual(
            compute_aov(empty_data), 0.0
        )

        self.assertTrue(
            revenue_by_group(
                empty_data, "category"
            ).empty
        )

        self.assertTrue(
            compute_order_statistics(
                empty_data
            ).isna().all()
        )
    def test_original_data_unchanged(self):
        original_data = self.data.copy(deep=True)

        compute_revenue(self.data)
        compute_units(self.data)
        compute_order_count(self.data)
        compute_aov(self.data)
        revenue_by_group(self.data, "category")
        compute_order_statistics(self.data)

        pd.testing.assert_frame_equal(
            self.data,
            original_data
        )

    def test_invalid_group_column(self):
        with self.assertRaises(ValueError):
            revenue_by_group(
                self.data, "unknown_column"
            )

if __name__ == "__main__":
    unittest.main()