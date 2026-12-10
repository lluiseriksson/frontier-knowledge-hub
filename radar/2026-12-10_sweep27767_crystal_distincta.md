# Sweep #27767 — DISTINCTA: Separating Distribution Matching from Discovery in Crystal Generation (`arXiv:2612.09074`, Cycle #3086)

- **Date:** 2026-12-10
- **Paper:** *DISTINCTA: Separating Distribution Matching from Discovery in Crystal Generation*, `arXiv:2612.09074` (`Machine Learning & Materials Science (cs.LG; cond-mat.mtrl-sci)`)
- **Contribution:** [#24976 — `contributions/2026-12-10_crystal_distincta/NOTE.md`](../contributions/2026-12-10_crystal_distincta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27672` | **Verifier SHA-256:** `00014237560b5ae2a9d2c8034106745d8fb1f3de684daee2df9446297208b163`
- **Verification:** **CLEAN PASS** — `python -W error verify_crystal_distincta.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CrystalDistincta.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q distribution-matching suites confirming exact empirical MMD identity, clipped retention/agreement ratios in [0,1], and MLIP hull calibration
- Formalized 20 Init-only Lean 4.36.0 theorems including mmd_linear_kernel_identity, rate_product_monotone_bound, and collapse_mixture_sum_weights (ALL_ZERO_BAD)
