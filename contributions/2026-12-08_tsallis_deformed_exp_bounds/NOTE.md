# Compact-support reciprocal-space measures from a d-deformed uncertainty principle: finite van Hove cusps at fixed band structure (`arXiv:2612.11210`)

- **Cycle:** `#2232` | **Contrib:** `#18898` | **Sweep:** `#20684`
- **Opportunity ID:** `OPP-2026-12-08-20714`
- **Domain:** `Deformed Exponentials & Reciprocal-Space DOS Measures (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_tsallis_deformed_exp_bounds.py`](./verify_tsallis_deformed_exp_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d64cbbc0ca4c55aaf9f4a6d60f35c8a53a66338471e9712758b9d750aab73d8`
- **Lean 4.36.0 Module:** [`lean/TsallisDeformedExpBounds.lean`](./lean/TsallisDeformedExpBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Tsallis compact-support positivity 1 + d q >= 0, quadratic Bernoulli bound (1 + x)^2 >= 1 + 2x, and DOS scaling monotonicity.

- Verified 3 exact-Q deformed Brillouin-zone weights confirming compact-support cutoff vanishing at d*q = -1
- Formalized 20 Init-only Lean 4.36.0 theorems including expBase_nonneg, bernoulli_ineq, and dosDeformed_le_g0 (ALL_ZERO_BAD)
