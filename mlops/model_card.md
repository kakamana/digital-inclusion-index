# Model Card — Digital-Inclusion Index

## Intended use
Decision aid for policy analysts comparing digital inclusion across Global-South countries: composite index, sub-index decomposition, peer comparison, gap to frontier, and DiD-style policy-impact analysis.

## Out of intended use
- Definitive country ranking.
- Causal claims on policy effects without checking pre-trends and other identifying assumptions.

## Training data
Synthetic ≥ 20,000 rows; calibrated to ITU IDI / WB DDD ranges. See `data/data_card.md`.

## Model family
- sklearn PCA + min-max normalization (composite)
- statsmodels OLS with two-way fixed effects (DiD)

## Metrics (target)
| Metric | Target |
|--------|--------|
| PC1+PC2 explained variance | ≥ 70% |
| Peer-comparison precision @ 5 | ≥ 0.75 |
| DiD 95% CI coverage | ≥ 0.93 |

## Limitations
- Synthetic data; rankings reflect generative process.
- Pre-trends test reported with each DiD effect — check before quoting.

## Ethical considerations
- Disclaimer in API response.
- Decision-aid framing throughout.
