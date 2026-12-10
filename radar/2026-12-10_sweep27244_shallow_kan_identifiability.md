# Sweep #27244 — Global Identifiability of Shallow Kolmogorov-Arnold Networks (`arXiv:2612.09318`, Cycle #3008)

- **Date:** 2026-12-10
- **Paper:** *Global Identifiability of Shallow Kolmogorov-Arnold Networks*, `arXiv:2612.09318` (`Machine Learning & Approximation Theory (cs.LG; stat.ML)`)
- **Contribution:** [#24523 — `contributions/2026-12-10_shallow_kan_identifiability/NOTE.md`](../contributions/2026-12-10_shallow_kan_identifiability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27149` | **Verifier SHA-256:** `05d18a7a6345decae547c5005cb84873b174fc42e184b82f4f1bdb917203a46f`
- **Verification:** **CLEAN PASS** — `python -W error verify_shallow_kan.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ShallowKANIdentifiability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering exact KAN gauge equivalence transformations, Jacobian rank-1 collinearity, and Hessian/third-order tensor scaling
- Formalized 20 Init-only Lean 4.36.0 theorems including inner_gauge_sum_three, collinear_transitive, and third_deriv_tensor_invariance (ALL_ZERO_BAD)
