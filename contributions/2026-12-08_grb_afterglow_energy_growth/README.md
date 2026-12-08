# Cycle #2120 — GRB Afterglow Energy-Growth & Density Stratification Bounds (`arXiv:2612.11485`)

- **Paper:** Sachin Pandey, Anwesha Sarma, Khushi Mehta, Kuldeep Kumar Sharma, *Energy-growth constraints from gamma-ray burst afterglow images: robustness to density and brightness evolution*, [`arXiv:2612.11485`](https://arxiv.org/abs/2612.11485) (`astro-ph.HE`, `astro-ph.IM`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_grb_afterglow_energy_growth.py`](./verify_grb_afterglow_energy_growth.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GrbAfterglowEnergyGrowth.lean`](./lean/GrbAfterglowEnergyGrowth.lean)

## Verified Core Results
1. **Energy-Injection & Image Size Index Coupling (`eq:r`, `eq:single`):** Exact rational verification of $r = \frac{1 + e}{4 - k}$, $h = \frac{1 + r}{2}$, and the wind-vs-ISM lower inequality $e = (4 - k)r - 1 \ge 2r - 1 = 4h - 3$ across stratification indices $k \in [0, 2]$.
2. **Afterglow Elongation Aspect-Ratio Bound (`main.tex`):** Exact check on $A_j \ge \max(2, (1 - \lambda)/r_j) \ge 2$ cleanly in $\mathbb{Q}$.
