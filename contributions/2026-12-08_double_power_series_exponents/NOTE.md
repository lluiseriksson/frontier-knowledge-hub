# Power Series Methods with Real Exponents for Double Sequences (`arXiv:2612.11073`)

- **Cycle:** `#1913` | **Contrib:** `#18424` | **Sweep:** `#19920`
- **Opportunity ID:** `OPP-2026-12-08-19950`
- **Domain:** `Summability Theory & Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_double_power_series_exponents.py`](./verify_double_power_series_exponents.py) — `CHECKS=295`, `OVERALL: ALL PASS`, `CERT_SHA256=5a9c03f1ac0ae3155c17519e05a0a9e9419cdfb453cf2674a8569d3a2110ce99`
- **Lean 4.36.0 Module:** [`lean/DoublePowerSeriesExponents.lean`](./lean/DoublePowerSeriesExponents.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes regularity, statistical density equivalence, and bivariate doubling Tauberian theorems linking generalized double power-series methods P_{p,q,r}^2 with classical methods and (N_bar,p) means.

- Verified exact Q column regularity ratios b^v (1 - b) <= 1 - b -> 0, polynomial bivariate doubling Pi(2X,Y) <= C Pi(X,Y), and exact checkerboard statistical density 1/4
- Formalized 20 Init-only Lean 4.36.0 theorems for regularity gap bounds, exact bivariate power doubling, and bounded exponent perturbations (ALL_ZERO_BAD)
