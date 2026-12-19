"""Shared definitions for the clean Gemel-Net table built in notebooks/02_preprocessing.ipynb.

Notebooks 03 (classification) and 04 (clustering) load the same table and the
same feature lists from here, so every notebook uses exactly the same data.
"""

### CODE ASSISTED BY CLAUDE ###
from pathlib import Path

import pandas as pd

PROCESSED_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "snapshots_2010_2024.csv"

NUMERIC_FEATURES = [
    "TOTAL_ASSETS", "AVG_ANNUAL_MANAGEMENT_FEE", "MONTHLY_YIELD", "YEAR_TO_DATE_YIELD",
    "YIELD_TRAILING_3_YRS", "YIELD_TRAILING_5_YRS", "AVG_ANNUAL_YIELD_TRAILING_3YRS",
    "AVG_ANNUAL_YIELD_TRAILING_5YRS", "STANDARD_DEVIATION", "ALPHA", "SHARPE_RATIO",
    "LIQUID_ASSETS_PERCENT", "fund_age", "net_flow_ratio", "stock_exposure_pct",
    "foreign_exposure_pct", "fx_exposure_pct", "excess_return", "return_prev_year",
    "is_young", "risk_missing",
]

CATEGORICAL_FEATURES = ["FUND_CLASSIFICATION", "SPECIALIZATION", "SUB_SPECIALIZATION",
                        "TARGET_POPULATION", "MANAGING_CORPORATION"]

TARGET = "target"


def load_processed():
    """Load the clean table and return train, validation and test as separate tables."""
    data = pd.read_csv(PROCESSED_PATH)
    train = data[data["split"] == "train"].copy()
    validation = data[data["split"] == "validation"].copy()
    test = data[data["split"] == "test"].copy()
    return train, validation, test
####
