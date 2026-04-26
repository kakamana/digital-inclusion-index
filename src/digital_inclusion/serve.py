"""Inference wrapper — composite, sub-indices, peer comparison, gap-to-frontier."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

from . import models
from .features import annual_means, normalize, sub_indices

PROCESSED = Path(__file__).resolve().parents[2] / "data" / "processed"


@lru_cache(maxsize=1)
def _load_artifacts():
    raw = pd.read_parquet(PROCESSED / "indicators.parquet")
    annual = annual_means(raw)
    norm = normalize(annual)
    try:
        comp_model = models.load("composite_pca.pkl")
    except FileNotFoundError:
        comp_model = models.fit_composite(norm)
    norm["composite"] = comp_model.transform(norm)
    sub = sub_indices(norm)
    panel = norm.merge(sub, on=["country", "year"])
    return dict(panel=panel, comp_model=comp_model)


def index_for(country: str, latest_only: bool = True) -> dict:
    art = _load_artifacts()
    panel = art["panel"]
    sub = panel[panel["country"] == country].sort_values("year")
    if sub.empty:
        raise ValueError(f"No data for country={country}")
    row = sub.iloc[-1] if latest_only else sub.iloc[-1]

    # Peer cohort: ±0.05 of composite at the same year
    same_year = panel[panel["year"] == row["year"]]
    cohort = same_year[(np.abs(same_year["composite"] - row["composite"]) <= 0.05) &
                       (same_year["country"] != country)]
    peers = cohort.sort_values("composite", ascending=False).head(5)
    frontier = same_year["composite"].max()
    gap = float(frontier - row["composite"])

    sub_index_block = {k: float(row[k]) for k in row.index if k.startswith("sub_")}
    return dict(
        composite=float(row["composite"]),
        sub_indices=sub_index_block,
        peer_comparison=peers[["country", "composite"]].assign(composite=lambda d: d["composite"].astype(float)).to_dict(orient="records"),
        gap_to_frontier=gap,
    )
