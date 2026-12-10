# A uniform bound for sums of powers of complex forms (`arXiv:2612.09441`)

- **Cycle:** `#2954` | **Contrib:** `#24099` | **Sweep:** `#26745`
- **Opportunity ID:** `OPP-2026-12-10-26650`
- **Domain:** `Commutative Algebra & Algebraic Geometry (math.AC; math.AG)`
- **Python Verifier (`-W error`):** [`verify_complex_forms_powers.py`](./verify_complex_forms_powers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=67d15d4bb93521246b7d39da3a77fdd8adf255d9d1ad1777ccb27c353ba349f5`
- **Lean 4.36.0 Module:** [`ComplexFormsPowerSums.lean`](./ComplexFormsPowerSums.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies homogeneous form dimension thresholds (k^{n-1} - 1) N_d < N_{kd} eq:threshold, strictly convex quadratic weight step differences W^{rs}_{ij} eq:minweight, and explicit binary Waring power-sum witnesses thm:main.

- Verified 3 exact-Q/Z suites covering eq:threshold across n=2,3, quadratic weight steps k*(2*i+1) + 2*r, and binary quadratic sum-of-squares expansions
- Formalized 20 Init-only Lean 4.36.0 theorems including binary_threshold_bound, minweight_i_step_diff, and poly_square_middle_coeff (ALL_ZERO_BAD)
