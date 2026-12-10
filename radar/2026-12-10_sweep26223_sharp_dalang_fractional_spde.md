# Sweep #26223 — A Sharp Dalang Condition for Time-Space Fractional SPDEs Driven by Fractional Gaussian Noise (`arXiv:2612.09631`, Cycle #2877)

- **Date:** 2026-12-10
- **Paper:** *A Sharp Dalang Condition for Time-Space Fractional SPDEs Driven by Fractional Gaussian Noise*, `arXiv:2612.09631` (`Stochastic PDEs & Harmonic Analysis, Time-Space Fractional SPDEs (math.PR)`)
- **Contribution:** [#23642 — `contributions/2026-12-10_sharp_dalang_fractional_spde/NOTE.md`](../contributions/2026-12-10_sharp_dalang_fractional_spde/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26128` | **Verifier SHA-256:** `e6735597ed174547f121a132e74bb99c400dfd4fe0ba44be9c349c0eed070290`
- **Verification:** **CLEAN PASS** — `python -W error verify_sharp_dalang_spde.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SharpDalangFractionalSPDE.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering sharp Dalang regimes, N_max thresholds (N_max=5 at (3/2,4)), classical 1D SHE kappa=1/2, and Hurst coupling alpha > 1 - H
- Formalized 20 Init-only Lean 4.36.0 theorems including master_dalang_iff, dalang_half_alpha_barrier, and gamma_alpha_lt_three_halves (ALL_ZERO_BAD)
