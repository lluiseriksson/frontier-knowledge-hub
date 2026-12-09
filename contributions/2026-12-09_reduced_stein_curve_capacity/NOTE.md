# Approximation in the mean and bounded point evaluations on reduced Stein curves (`arXiv:2612.10102`)

- **Cycle:** `#2696` | **Contrib:** `#22301` | **Sweep:** `#24707`
- **Opportunity ID:** `OPP-2026-12-09-24612`
- **Domain:** `Complex Variables, Analytic Capacity & Reduced Stein Curves (math.CV)`
- **Python Verifier (`-W error`):** [`verify_reduced_stein_curve_capacity.py`](./verify_reduced_stein_curve_capacity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=403238d64ebb3d5243abb9e7a3f03d9d14079032b9cdc5a6ca96ec52c04bc40f`
- **Lean 4.36.0 Module:** [`lean/ReducedSteinCurveCapacity.lean`](./lean/ReducedSteinCurveCapacity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies uniform local norming analytic capacity threshold gamma(E) < eps0 * r / 2, Szego denominator bounds, and area-mean point estimates.

- Verified 3 exact-Q uniform norming thresholds, ARS rational bracket area estimates, and Szego outer-factor disk denominator bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including capacity_norming_gap_pos, szego_den_pos, and cauchy_kernel_antisymmetry (ALL_ZERO_BAD)
