# Spatial-Block Bagged Predictive Posteriors for Non-Gaussian Environmental Fields (`arXiv:2612.11689`)

- **Cycle:** `#2016` | **Contrib:** `#18527` | **Sweep:** `#20023`
- **Opportunity ID:** `OPP-2026-12-08-20053`
- **Domain:** `Spatial Statistics & Non-Gaussian UQ (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_spatial_block_predictive_posteriors.py`](./verify_spatial_block_predictive_posteriors.py) — `CHECKS=96`, `OVERALL: ALL PASS`, `CERT_SHA256=111a42a829c81fb079f80ebbba33f32a9d32a4baa721a947a460b4205df735e8`
- **Lean 4.36.0 Module:** [`lean/SpatialBlockPredictivePosteriors.lean`](./lean/SpatialBlockPredictivePosteriors.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies C^2 quintic seam kernel w(u)+w(1-u)=1, Frechet-Hoeffding comonotonic seam variance gap 2*psi*(1-psi)*(1-rho)*sL*sR >= 0, and Vecchia SPD quadratic decomposition.

- Verified 96 exact-Q quintic seam derivatives, comonotonic variance gaps, sequential Vecchia (I-C)^-1 D (I-C)^-T SPD forms, and LRV inflation ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including seam_weights_sum_one, comonotonic_gap_nonneg, and vecchia_quad_term_nonneg (ALL_ZERO_BAD)
