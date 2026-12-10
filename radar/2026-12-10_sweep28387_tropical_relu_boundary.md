# Sweep #28387 — Tropical Boundary Complexity of Deep ReLU Binary Classifiers (`arXiv:2612.08594`, Cycle #3261)

- **Date:** 2026-12-10
- **Paper:** *Tropical Boundary Complexity of Deep ReLU Binary Classifiers*, `arXiv:2612.08594` (`Machine Learning (cs.LG; stat.ML)`)
- **Contribution:** [#25516 — `contributions/2026-12-10_tropical_relu_boundary/NOTE.md`](../contributions/2026-12-10_tropical_relu_boundary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28292` | **Verifier SHA-256:** `6829d57d0f60dfc015b7026a5c4a4883507ccce8dc156bfd3f5448be59785761`
- **Verification:** **CLEAN PASS** — `python -W error verify_tropical_relu_boundary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TropicalReluBoundary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tropical ReLU complexity suites confirming positive/negative weight-generator splits, depth-invariant He scaling, and exact boundary zero-locus x = 4/3
- Formalized 20 Init-only Lean 4.36.0 theorems including generator_beta_difference, generator_beta_abs_sum, and generator_frobenius_nonneg (ALL_ZERO_BAD)
