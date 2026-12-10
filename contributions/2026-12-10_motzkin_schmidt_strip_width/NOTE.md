# On the Motzkin-Schmidt strip problem (`arXiv:2612.09811`)

- **Cycle:** `#2834` | **Contrib:** `#23224` | **Sweep:** `#25735`
- **Opportunity ID:** `OPP-2026-12-10-25640`
- **Domain:** `Discrete & Metric Geometry, Motzkin-Schmidt Strip Problem (math.CO, math.CA, math.MG)`
- **Python Verifier (`-W error`):** [`verify_motzkin_schmidt_strip.py`](./verify_motzkin_schmidt_strip.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ece1c417e429d48a4397fe5e65ba0fb1f0265be41ea467b600aa000fb8513279`
- **Lean 4.36.0 Module:** [`MotzkinSchmidtStrip.lean`](./MotzkinSchmidtStrip.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies sharp-prefix threshold 194/103 < 2 explaining (8/5)*10^-12 / 16 = 10^-13, upper width slack 5/3 - 3/4 = 11/12, exact slope-factor twice-area, and Cantor IFS contraction 3/8 < 1/2.

- Verified 3 exact-Q suites covering Motzkin-Schmidt width/exponent ratios, exact slope determinant area factorization, and Markov stationary equations
- Formalized 20 Init-only Lean 4.36.0 theorems including signed_area_translation_invariant, mass_equation_cleared_denoms, and exponent_threshold_194_103 (ALL_ZERO_BAD)
