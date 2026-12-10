# Sweep #25752 — Sharp source thresholds and higher-order Sobolev regularity for degenerate elliptic equations (`arXiv:2612.09698`, Cycle #2851)

- **Date:** 2026-12-10
- **Paper:** *Sharp source thresholds and higher-order Sobolev regularity for degenerate elliptic equations*, `arXiv:2612.09698` (`Analysis of PDEs & Harmonic Analysis, Degenerate Elliptic Besov Thresholds (math.AP)`)
- **Contribution:** [#23241 — `contributions/2026-12-10_sharp_besov_degenerate_elliptic/NOTE.md`](../contributions/2026-12-10_sharp_besov_degenerate_elliptic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25657` | **Verifier SHA-256:** `3751eb0da0268249fd45bf1ae0a8bf28cf1c7bb8fcc36f41a039e871a3f32159`
- **Verification:** **CLEAN PASS** — `python -W error verify_besov_thresholds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SharpBesovDegenerateElliptic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering planar Besov transition around p = 2 + sqrt(3), 1 + 2p/(p-1)^2 strict antitonicity, and Holder thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems including phase_transition_identity, nontrivial_below_two_for_p_ge_four, and besov_beta_plus_a_one (ALL_ZERO_BAD)
