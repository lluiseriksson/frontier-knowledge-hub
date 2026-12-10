# Sweep #26745 — A uniform bound for sums of powers of complex forms (`arXiv:2612.09441`, Cycle #2954)

- **Date:** 2026-12-10
- **Paper:** *A uniform bound for sums of powers of complex forms*, `arXiv:2612.09441` (`Commutative Algebra & Algebraic Geometry (math.AC; math.AG)`)
- **Contribution:** [#24099 — `contributions/2026-12-10_complex_forms_power_sums/NOTE.md`](../contributions/2026-12-10_complex_forms_power_sums/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26650` | **Verifier SHA-256:** `67d15d4bb93521246b7d39da3a77fdd8adf255d9d1ad1777ccb27c353ba349f5`
- **Verification:** **CLEAN PASS** — `python -W error verify_complex_forms_powers.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ComplexFormsPowerSums.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q/Z suites covering eq:threshold across n=2,3, quadratic weight steps k*(2*i+1) + 2*r, and binary quadratic sum-of-squares expansions
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_threshold_bound, minweight_i_step_diff, and poly_square_middle_coeff (ALL_ZERO_BAD)
