# One-Step Feature Learning in Two-Layer Networks: Polynomial Features (`arXiv:2612.15423`)

- **Cycle:** `#3420` | **Contrib:** `#26790` | **Sweep:** `#29881`
- **Opportunity ID:** `OPP-2026-12-10-29786`
- **Domain:** `Machine Learning (stat.ML); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_one_step_hermite_wick_features.py`](./verify_one_step_hermite_wick_features.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c7eec73784b4cedfa5e17b13f0ba6d5c137e0f869a7f3b34a3dc75f5d8d3e296`
- **Lean 4.36.0 Module:** [`OneStepHermiteWickFeatures.lean`](./OneStepHermiteWickFeatures.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies generalized Hermite Wick variance-shift contraction He_2^{tau1}(z) - He_2^{tau0}(z) = tau0^2 - tau1^2 (eq:he-k), rank-sensitive Hadamard Frobenius bound ||A o B||_F <= sqrt(r)*||A||_max*||B||_F (lem:hadamard-rank), and weight-decay geometric contraction (1 - eta*lam_wd)^{2j}.

- Verified 3 exact-Q feature-learning suites confirming generalized Hermite degree-2/3 Wick shifts, rank-1 Hadamard bounds, and weight-decay contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including hermite_deg2_variance_shift, hermite_deg3_variance_shift, and hadamard_entry_bound (ALL_ZERO_BAD)
