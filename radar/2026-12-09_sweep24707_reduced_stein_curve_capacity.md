# Sweep #24707 — Approximation in the mean and bounded point evaluations on reduced Stein curves (`arXiv:2612.10102`, Cycle #2696)

- **Date:** 2026-12-09
- **Paper:** *Approximation in the mean and bounded point evaluations on reduced Stein curves*, `arXiv:2612.10102` (`Complex Variables, Analytic Capacity & Reduced Stein Curves (math.CV)`)
- **Contribution:** [#22301 — `contributions/2026-12-09_reduced_stein_curve_capacity/NOTE.md`](../contributions/2026-12-09_reduced_stein_curve_capacity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24612` | **Verifier SHA-256:** `403238d64ebb3d5243abb9e7a3f03d9d14079032b9cdc5a6ca96ec52c04bc40f`
- **Verification:** **CLEAN PASS** — `python -W error verify_reduced_stein_curve_capacity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReducedSteinCurveCapacity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q uniform norming thresholds, ARS rational bracket area estimates, and Szego outer-factor disk denominator bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including capacity_norming_gap_pos, szego_den_pos, and cauchy_kernel_antisymmetry (ALL_ZERO_BAD)
