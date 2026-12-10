# Information density of multimodal evidence across transportation tasks (`arXiv:2612.08499`)

- **Cycle:** `#3291` | **Contrib:** `#25876` | **Sweep:** `#28862`
- **Opportunity ID:** `OPP-2026-12-10-28767`
- **Domain:** `AI / Computational Science / Machine Learning (cs.AI; cs.CE; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_multimodal_info_density.py`](./verify_multimodal_info_density.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f76b2930f61fb849b1dee687d0c80e5802e5521b9e5a1d31eb8c6f354382cc67`
- **Lean 4.36.0 Module:** [`MultimodalInfoDensity.lean`](./MultimodalInfoDensity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cohen-adjusted accuracy lift kappa = (a - 1/K)/(1 - 1/K) across [0, 1/2, 1] (eq:kappa), exact dyadic KL region density rho_i = (1/4)/(5/2) = 1/10 bits/token (eq:region), and telescoping multimodal evidence gains sum = 3 (eq:gain, eq:rho).

- Verified 3 exact-Q multimodal-information suites confirming normalized kappa calibration, exact dyadic KL density 1/10, and telescoping sequential likelihood gains
- Formalized 20 Init-only Lean 4.36.0 theorems including gain_telescoping_three, kappa_bounds_nonneg, and eps_smoothing_pos (ALL_ZERO_BAD)
