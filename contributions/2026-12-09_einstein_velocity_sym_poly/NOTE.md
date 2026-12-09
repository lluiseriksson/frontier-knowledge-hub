# Relativistic Velocity Addition, Symmetric Polynomials, and a Probabilistic Interpretation (`arXiv:2612.10766`)

- **Cycle:** `#2435` | **Contrib:** `#20561` | **Sweep:** `#22667`
- **Opportunity ID:** `OPP-2026-12-09-22257`
- **Domain:** `Relativistic Velocity Addition & Symmetric Polynomials (math-ph, physics.data-an)`
- **Python Verifier (`-W error`):** [`verify_einstein_velocity_sym_poly.py`](./verify_einstein_velocity_sym_poly.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=72dd60f7c90da8425f757b500d0f3130c4e311551b67bd0637b5dc04313966cb`
- **Lean 4.36.0 Module:** [`lean/EinsteinVelocitySymPoly.lean`](./lean/EinsteinVelocitySymPoly.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies subluminal closure |u (+) v| < 1 via Cayley factorizations (s^2 + uv)^2 - s^2(u+v)^2 = (s^2 - u^2)(s^2 - v^2) and rapidity product law.

- Verified 3 exact-Q subluminal velocity addition closure, associativity/rapidity Cayley product, and nonnegative cone checks
- Formalized 20 Init-only Lean 4.36.0 theorems including e_den_sub_num, e_subluminal_upper, and e_rapidity_product_gap (ALL_ZERO_BAD)
