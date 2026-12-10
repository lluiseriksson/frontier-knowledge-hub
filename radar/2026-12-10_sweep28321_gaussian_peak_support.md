# Sweep #28321 — Support Transitions and the High-Amplitude Counting Law for the Peak-Constrained Scalar Gaussian Channel (`arXiv:2612.08808`, Cycle #3195)

- **Date:** 2026-12-10
- **Paper:** *Support Transitions and the High-Amplitude Counting Law for the Peak-Constrained Scalar Gaussian Channel*, `arXiv:2612.08808` (`Information Theory (cs.IT)`)
- **Contribution:** [#25450 — `contributions/2026-12-10_gaussian_peak_support/NOTE.md`](../contributions/2026-12-10_gaussian_peak_support/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28226` | **Verifier SHA-256:** `d4aa5099eb9c4319e0672320a43079f9a01d42e70e3e74449213eca9b55033ed`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaussian_peak_support.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaussianPeakSupport.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q channel-capacity suites confirming strict staircase thresholds, multiplicity gap (2n)-(2n-1)=1, and symmetric atom moments
- Formalized 20 Init-only Lean 4.36.0 theorems including multiplicity_budget_strict_gap, even_sign_test_nonpos, and symmetric_atoms_second_moment (ALL_ZERO_BAD)
