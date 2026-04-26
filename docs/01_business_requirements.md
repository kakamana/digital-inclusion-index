# Business Requirements — Global South Digital-Inclusion Index

## 1. Problem Statement
Policy teams need a **transparent, decomposable** digital-inclusion index for Global-South countries that surfaces (a) the composite, (b) sub-index breakdown, (c) peer-cohort comparison, (d) distance to frontier, and (e) — when relevant — a difference-in-differences view of a documented policy intervention.

## 2. Stakeholders
| Role | Interest | Success criterion |
|------|----------|-------------------|
| Policy analyst | Prioritise interventions | composite + sub-index per country |
| ITU / WB analyst | Reproducible composite | PCA components match documented variance |
| Policy evaluator | Did intervention X work | DiD with 95% CI |

## 3. Business Objectives
1. Composite index per (country, year) with PC1+PC2 explained variance ≥ 70%.
2. Sub-index breakdown returned alongside the composite.
3. Peer-cohort comparison + gap-to-frontier scalar.
4. DiD pipeline available for documented interventions.

## 4. KPIs
| KPI | Target | Baseline |
|-----|--------|----------|
| PC1+PC2 explained variance | ≥ 70% | n/a |
| Peer-comparison precision @ 5 | ≥ 0.75 | 0.45 |
| DiD 95% CI coverage | ≥ 0.93 | n/a |

## 5. Scope
**In scope:** annual country-level indicators.
**Out of scope:** sub-national indicators, individual-level data.

## 6. Risks
| Risk | Mitigation |
|------|------------|
| Composite weighting reads as "the truth" | Methodology doc explains PCA weighting & sensitivity |
| DiD parallel-trends violated | Pre-treatment trend test reported with effect |
