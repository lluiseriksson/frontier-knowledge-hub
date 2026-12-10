# Recovering Body-Specific Motion in Visual World Models of Cartoon Characters (`arXiv:2612.08822`)

- **Cycle:** `#3192` | **Contrib:** `#25447` | **Sweep:** `#28318`
- **Opportunity ID:** `OPP-2026-12-10-28223`
- **Domain:** `Computer Vision / Machine Learning (cs.CV; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_cartoon_body_motion.py`](./verify_cartoon_body_motion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3e3a08a7aa39441c7bdcfffafd9fd1bc167587ef17a5b91ea21d702eaba35d40`
- **Lean 4.36.0 Module:** [`CartoonBodyMotion.lean`](./CartoonBodyMotion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies FiLM-modulated residual motion dynamics eq:enc/eq:pred/eq:film, rollout MSE aggregation eq:one/eq:roll, and 5x body-weighted pixel decoder loss eq:dec.

- Verified 3 exact-Q world-model suites confirming body context averaging, FiLM affine modulation, exact rollout MSE 1/8, and 5x body-pixel weighted loss 11/150
- Formalized 20 Init-only Lean 4.36.0 theorems including film_zero_modulation_identity, weighted_mse_nonneg, and pixel_weight_sum_bound (ALL_ZERO_BAD)
