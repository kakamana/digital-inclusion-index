"""Models — PCA composite + statsmodels DiD."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.decomposition import PCA

from .features import INDICATORS, normalize, sub_indices

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class CompositeModel:
    pca: PCA
    weights: np.ndarray  # final non-negative weights
    indicators: list

    def transform(self, df_normalised: pd.DataFrame) -> pd.Series:
        X = df_normalised[self.indicators].values
        score = X @ self.weights
        # Min-max to [0,1] across the panel
        mn, mx = score.min(), score.max()
        return pd.Series((score - mn) / (mx - mn + 1e-12), index=df_normalised.index, name="composite")


def fit_composite(annual_normalised: pd.DataFrame, n_components: int = 2) -> CompositeModel:
    pca = PCA(n_components=n_components)
    pca.fit(annual_normalised[INDICATORS].values)
    raw_w = pca.components_[0]
    # If PC1 has more negative loadings than positive, flip sign so higher = better
    if (raw_w < 0).sum() > (raw_w > 0).sum():
        raw_w = -raw_w
    raw_w = np.clip(raw_w, 0, None)
    if raw_w.sum() == 0:
        raw_w = np.ones_like(raw_w)
    weights = raw_w / raw_w.sum()
    return CompositeModel(pca=pca, weights=weights, indicators=INDICATORS)


def did_estimate(panel_with_composite: pd.DataFrame, treated: list[str], treatment_year: int) -> dict:
    """Two-way fixed-effects DiD on the composite."""
    df = panel_with_composite.copy()
    df["treated"] = df["country"].isin(treated).astype(int)
    df["post"] = (df["year"] >= treatment_year).astype(int)
    df["did"] = df["treated"] * df["post"]
    # Country + year FEs via dummies
    country_dummies = pd.get_dummies(df["country"], prefix="c", drop_first=True, dtype=float)
    year_dummies = pd.get_dummies(df["year"], prefix="y", drop_first=True, dtype=float)
    X = pd.concat([df[["did"]].astype(float), country_dummies, year_dummies], axis=1)
    X = sm.add_constant(X)
    y = df["composite"].astype(float)
    res = sm.OLS(y, X).fit(cov_type="HC1")
    coef = float(res.params["did"])
    ci_low, ci_high = res.conf_int().loc["did"].values
    pval = float(res.pvalues["did"])
    return {
        "did_effect": coef,
        "did_ci95": [float(ci_low), float(ci_high)],
        "did_pvalue": pval,
        "n_obs": int(res.nobs),
    }


def pre_trend_test(panel_with_composite: pd.DataFrame, treated: list[str], treatment_year: int) -> dict:
    """Test parallel-trends pre-treatment by interacting year with treated indicator."""
    df = panel_with_composite[panel_with_composite["year"] < treatment_year].copy()
    df["treated"] = df["country"].isin(treated).astype(int)
    df["year_c"] = df["year"] - df["year"].mean()
    df["interaction"] = df["treated"] * df["year_c"]
    X = sm.add_constant(df[["treated", "year_c", "interaction"]].astype(float))
    res = sm.OLS(df["composite"].astype(float), X).fit(cov_type="HC1")
    return {
        "pre_trend_pvalue": float(res.pvalues["interaction"]),
        "interaction_coef": float(res.params["interaction"]),
    }


def save(obj, name: str) -> Path:
    path = MODEL_DIR / name
    joblib.dump(obj, path)
    return path


def load(name: str):
    return joblib.load(MODEL_DIR / name)
