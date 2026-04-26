# Feasibility Study — Digital-Inclusion Index

## 1. Data feasibility
- Synthetic ≥ 20,000 rows (country × year × draws).
- Calibration to ITU IDI + WB DDD schemas.

## 2. Technical feasibility
| Component | Tech | Risk |
|-----------|------|------|
| PCA + min-max normalisation | sklearn | Low |
| DiD | statsmodels OLS with TWFE | Low |
| API/UI | FastAPI / Next.js | Low |

## 3. Operational feasibility
- All deps Dataiku-compatible.

## 4. Ethical / governance
- No PII; aggregated country-level.
- DiD outputs labelled as "estimated" with CIs and pre-trend caveat.

## 5. Decision: GO.
