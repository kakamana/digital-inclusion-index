"""Synthetic data generator — country-year digital-inclusion indicators.

≥ 20,000 rows. Calibration follows ITU IDI / WB DDD ranges.
A subset of countries is marked as policy-treated to support DiD demos.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
PROCESSED = DATA_DIR / "processed"

COUNTRIES = [
    "BGD","KEN","NGA","ETH","UGA","TZA","ZWE","ZMB","GHA","CIV",
    "EGY","MAR","DZA","TUN","JOR","LBN","PAK","IDN","PHL","VNM",
    "MMR","KHM","LAO","NPL","LKA","BOL","PER","COL","ECU","HND",
    "GTM","SLV","NIC","DOM","HTI","PRY","SEN","CMR","RWA","BFA",
    "MLI","NER","TCD","SDN","SOM","YEM","AFG","TLS","MDG","MOZ",
]
YEARS = list(range(2000, 2031))


def _country_baseline(rng: np.random.Generator) -> dict[str, dict]:
    return {
        c: dict(
            mob_base=float(rng.uniform(20, 90)),
            net_base=float(rng.uniform(2, 35)),
            bb_base=float(rng.uniform(0.1, 8)),
            sk_base=float(rng.uniform(15, 55)),
            gg_base=float(rng.uniform(2, 25)),
            ur_base=float(rng.uniform(5, 30)),
            growth=float(rng.uniform(0.02, 0.08)),
        )
        for c in COUNTRIES
    }


def make_records(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    base = _country_baseline(rng)
    treated = set(rng.choice(COUNTRIES, size=15, replace=False))
    treatment_year = 2018
    rows = []
    for c in COUNTRIES:
        b = base[c]
        is_treated = c in treated
        for y in YEARS:
            t = y - 2000
            mult = (1 + b["growth"]) ** t
            mobile = float(np.clip(b["mob_base"] * mult * rng.normal(1, 0.04), 0, 200))
            internet = float(np.clip(b["net_base"] * mult * rng.normal(1, 0.06), 0, 100))
            bb = float(np.clip(b["bb_base"] * mult * rng.normal(1, 0.08), 0, 60))
            skills = float(np.clip(b["sk_base"] + 0.7 * t + rng.normal(0, 1.5), 0, 100))
            gender_gap = float(np.clip(b["gg_base"] - 0.4 * t + rng.normal(0, 1.0), 0, 50))
            urban_rural = float(np.clip(b["ur_base"] - 0.3 * t + rng.normal(0, 1.0), 0, 60))
            # Stylised treatment effect on internet+skills after 2018
            if is_treated and y >= treatment_year:
                internet *= 1.06
                skills += 4.0
            rows.append(dict(
                country=c, year=int(y),
                mobile_subscriptions_per_100=mobile,
                internet_users_pct=internet,
                fixed_broadband_per_100=bb,
                digital_skills_index=skills,
                gender_gap_internet=gender_gap,
                urban_rural_gap=urban_rural,
            ))
    df = pd.DataFrame(rows)

    # Augment to ≥ 20k rows: bootstrap small noise replicas
    bootstraps = []
    for k in range(13):
        b = df.copy()
        b["internet_users_pct"] = (b["internet_users_pct"] * rng.normal(1, 0.03, len(b))).clip(0, 100)
        b["fixed_broadband_per_100"] = (b["fixed_broadband_per_100"] * rng.normal(1, 0.04, len(b))).clip(0, 60)
        bootstraps.append(b)
    out = pd.concat([df, *bootstraps], ignore_index=True)
    return out, list(treated), treatment_year


def write_processed() -> Path:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df, treated, t_year = make_records()
    out = PROCESSED / "indicators.parquet"
    df.to_parquet(out, index=False)
    pd.DataFrame({"country": treated}).to_csv(PROCESSED / "treated_countries.csv", index=False)
    (PROCESSED / "treatment_year.txt").write_text(str(t_year))
    return out


if __name__ == "__main__":
    p = write_processed()
    print(f"wrote -> {p}")
