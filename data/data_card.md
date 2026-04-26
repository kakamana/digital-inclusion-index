# Data Card — #134 Digital-Inclusion Index

## Composition
Synthetic country-year indicator records, ≥ 20,000 rows. Calibrated to ITU IDI + WB DDD ranges.

## Schema

| Column | Type | Description |
|---|---|---|
| `country` | str | ISO-3 |
| `year` | int | 2000-2030 |
| `mobile_subscriptions_per_100` | float | per 100 people |
| `internet_users_pct` | float | percentage |
| `fixed_broadband_per_100` | float | per 100 people |
| `digital_skills_index` | float | 0-100 |
| `gender_gap_internet` | float | M − F percentage points |
| `urban_rural_gap` | float | urban − rural percentage points |

## PII
None.

## Reproducing
```bash
python -m digital_inclusion.data
```
Deterministic with seed = 42.
