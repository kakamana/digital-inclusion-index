"""Feature engineering — sub-index normalisation."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

INDICATORS = [
    "mobile_subscriptions_per_100",
    "internet_users_pct",
    "fixed_broadband_per_100",
    "digital_skills_index",
    "gender_gap_internet",
    "urban_rural_gap",
]
GAP_INDICATORS = ("gender_gap_internet", "urban_rural_gap")


def annual_means(df: pd.DataFrame) -> pd.DataFrame:
    """Collapse the bootstrapped rows into per-(country, year) means."""
    return df.groupby(["country", "year"], as_index=False)[INDICATORS].mean()


def normalize(df: pd.DataFrame) -> pd.DataFrame:
    """Min-max [0,1] per indicator. Gap indicators are inverted (1 = closed gap)."""
    out = df.copy()
    scaler = MinMaxScaler()
    out[INDICATORS] = scaler.fit_transform(out[INDICATORS])
    for col in GAP_INDICATORS:
        out[col] = 1.0 - out[col]
    return out


SUB_INDEX_NAMES = {
    "infrastructure":  ["mobile_subscriptions_per_100", "fixed_broadband_per_100"],
    "use":             ["internet_users_pct"],
    "skills":          ["digital_skills_index"],
    "equity":          ["gender_gap_internet", "urban_rural_gap"],
}


def sub_indices(normalised: pd.DataFrame) -> pd.DataFrame:
    """Per-country-year sub-index averages."""
    out = normalised[["country", "year"]].copy()
    for name, cols in SUB_INDEX_NAMES.items():
        out[f"sub_{name}"] = normalised[cols].mean(axis=1)
    return out
