# Support Transitions and the High-Amplitude Counting Law for the Peak-Constrained Scalar Gaussian Channel (`arXiv:2612.08808`)

- **Cycle:** `#3195` | **Contrib:** `#25450` | **Sweep:** `#28321`
- **Opportunity ID:** `OPP-2026-12-10-28226`
- **Domain:** `Information Theory (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_gaussian_peak_support.py`](./verify_gaussian_peak_support.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d4aa5099eb9c4319e0672320a43079f9a01d42e70e3e74449213eca9b55033ed`
- **Lean 4.36.0 Module:** [`GaussianPeakSupport.lean`](./GaussianPeakSupport.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies peak-constrained Gaussian staircase transition thresholds thm:staircase, multiplicity budgets 2n-1 and 2n ph:budget, sign classification E <= 0 ph:test/ph:classification, and symmetric moment bounds.

- Verified 3 exact-Q channel-capacity suites confirming strict staircase thresholds, multiplicity gap (2n)-(2n-1)=1, and symmetric atom moments
- Formalized 20 Init-only Lean 4.36.0 theorems including multiplicity_budget_strict_gap, even_sign_test_nonpos, and symmetric_atoms_second_moment (ALL_ZERO_BAD)
