# Sweep #28318 — Recovering Body-Specific Motion in Visual World Models of Cartoon Characters (`arXiv:2612.08822`, Cycle #3192)

- **Date:** 2026-12-10
- **Paper:** *Recovering Body-Specific Motion in Visual World Models of Cartoon Characters*, `arXiv:2612.08822` (`Computer Vision / Machine Learning (cs.CV; cs.LG)`)
- **Contribution:** [#25447 — `contributions/2026-12-10_cartoon_body_motion/NOTE.md`](../contributions/2026-12-10_cartoon_body_motion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28223` | **Verifier SHA-256:** `3e3a08a7aa39441c7bdcfffafd9fd1bc167587ef17a5b91ea21d702eaba35d40`
- **Verification:** **CLEAN PASS** — `python -W error verify_cartoon_body_motion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CartoonBodyMotion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q world-model suites confirming body context averaging, FiLM affine modulation, exact rollout MSE 1/8, and 5x body-pixel weighted loss 11/150
- Formalized 20 Init-only Lean 4.36.0 theorems including film_zero_modulation_identity, weighted_mse_nonneg, and pixel_weight_sum_bound (ALL_ZERO_BAD)
