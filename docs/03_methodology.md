# Methodology — Digital-Inclusion Index

## 1. Indicator set

Per (country, year):
- `mobile_subscriptions_per_100`
- `internet_users_pct`
- `fixed_broadband_per_100`
- `digital_skills_index` (0-100)
- `gender_gap_internet` (signed, m − f)
- `urban_rural_gap` (signed, urban − rural)

## 2. Sub-indices (min-max normalised)

For each indicator $x$, with country-year sample min/max:

$$ \tilde{x} = \frac{x - \min(x)}{\max(x) - \min(x)} \in [0, 1] $$

For "gap" indicators we invert (so 1 = closed gap).

## 3. Composite — PCA

Fit PCA on the 6 normalised indicators; the **composite** is a weighted sum:

$$ I_{cy} = \sum_k w_k \, z_k^{cy} $$

with $w_k$ = PC1 component loadings (rescaled to non-negative if PC1 happens to load negatively on a particular axis), then min-max-normalised across the panel.

## 4. Peer comparison + gap-to-frontier

For country $c$ at year $y$, the **peer cohort** is the set of countries within ±0.05 of $c$'s prior-year composite. The **gap-to-frontier** is $\max_c I_{c,y} - I_{c,y}$.

## 5. Difference-in-differences (DiD)

Two-way fixed-effects OLS via statsmodels:

$$ I_{cy} = \alpha_c + \delta_y + \beta \cdot D_{cy} + \epsilon_{cy} $$

where $D_{cy} = \mathbb{1}[c \in \text{treated} \wedge y \geq y_{trt}]$.

Pre-trend test: regress $I_{cy}$ on year interacted with treatment indicator over the pre-period; report p-value.

## 6. References

- ITU — *Digital Development Dashboard*, *ICT Development Index*.
- World Bank — *Digital Development Diagnostics*.
- OECD — *Going Digital Toolkit*.
- Angrist & Pischke, *Mostly Harmless Econometrics*, 2009 (DiD treatment).
