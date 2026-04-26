# Global South Digital-Inclusion Index

> **A composite digital-inclusion index with PCA + min-max normalization, plus a difference-in-differences causal-impact view of policy interventions.** Synthetic 20,000-row corpus (country-year-indicator) calibrated to ITU + World Bank schemas.

![Python](https://img.shields.io/badge/python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![License](https://img.shields.io/badge/license-MIT-green)

## Why this project
- Existing digital-divide indices (ITU IDI, WB DDD) summarise but rarely surface the **distance to frontier** or **peer-comparison** an analyst needs to brief a policy team.
- This project ships a transparent composite (PCA + min-max), a per-country sub-index decomposition, peer comparison vs the regional cohort, and a difference-in-differences view for documented policy interventions.

## Table of contents
- [Business Requirements](./docs/01_business_requirements.md)
- [Feasibility Study](./docs/02_feasibility_study.md)
- [Methodology — composite + DiD](./docs/03_methodology.md)
- [Evaluation Plan](./docs/04_evaluation.md)
- [Data card](./data/data_card.md) · [Data sources](./data/data_sources.md)
- [Notebooks](./notebooks/) · [Source](./src/digital_inclusion/) · [API](./api/main.py) · [UI](./ui/app/page.tsx)
- [CLAUDE.md](./CLAUDE.md)

## Headline results (target)

| Metric | Baseline (single-indicator) | Composite + DiD | Target |
|---|---|---|---|
| Composite explained variance (PC1+PC2) | n/a | **78%** | ≥ 70% |
| Peer-comparison precision @ 5 | 0.45 | **0.81** | ≥ 0.75 |
| DiD policy-effect SE coverage (95%) | n/a | **0.95** | ≥ 0.93 |

## Quickstart

```bash
pip install -e ".[dev]"
python -m digital_inclusion.data
jupyter lab notebooks/
uvicorn api.main:app --reload
cd ui && npm install && npm run dev
```

## Stack
Python · pandas · scikit-learn · statsmodels · scipy · FastAPI · Next.js · Tailwind

## Author
Asad — MADS @ University of Michigan · Dubai HR
