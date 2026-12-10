# Sweep #29881 — One-Step Feature Learning in Two-Layer Networks: Polynomial Features (`arXiv:2612.15423`, Cycle #3420)

- **Date:** 2026-12-10
- **Paper:** *One-Step Feature Learning in Two-Layer Networks: Polynomial Features*, `arXiv:2612.15423` (`Machine Learning (stat.ML); Artificial Intelligence (cs.AI)`)
- **Contribution:** [#26790 — `contributions/2026-12-10_one_step_hermite_wick_features/NOTE.md`](../contributions/2026-12-10_one_step_hermite_wick_features/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29786` | **Verifier SHA-256:** `c7eec73784b4cedfa5e17b13f0ba6d5c137e0f869a7f3b34a3dc75f5d8d3e296`
- **Verification:** **CLEAN PASS** — `python -W error verify_one_step_hermite_wick_features.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true OneStepHermiteWickFeatures.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q feature-learning suites confirming generalized Hermite degree-2/3 Wick shifts, rank-1 Hadamard bounds, and weight-decay contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including hermite_deg2_variance_shift, hermite_deg3_variance_shift, and hadamard_entry_bound (ALL_ZERO_BAD)
