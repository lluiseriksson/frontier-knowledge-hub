# Sweep #28340 — Preconditioning and Momentum Are All You Need for High-dimensional Linear Regression (`arXiv:2612.08755`, Cycle #3214)

- **Date:** 2026-12-10
- **Paper:** *Preconditioning and Momentum Are All You Need for High-dimensional Linear Regression*, `arXiv:2612.08755` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25469 — `contributions/2026-12-10_preconditioned_momentum_reg/NOTE.md`](../contributions/2026-12-10_preconditioned_momentum_reg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28245` | **Verifier SHA-256:** `90044b810c20d6a9bc192dd700aef70ee5ee0e04152e339107e47a48abb221e1`
- **Verification:** **CLEAN PASS** — `python -W error verify_preconditioned_momentum_reg.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PreconditionedMomentumReg.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q high-dimensional regression suites confirming nu/rho critical thresholds, inverse-square spectral envelope, and exact minimax sum 105/4096
- Formalized 20 Init-only Lean 4.36.0 theorems including one_minus_nu_square_identity, excess_risk_term_nonneg, and nu_numerator_pos (ALL_ZERO_BAD)
