# Semi-continuous invariants and rigidity in varieties of algebras (`arXiv:2612.10282`)

- **Cycle:** `#2629` | **Contrib:** `#21864` | **Sweep:** `#24195`
- **Opportunity ID:** `OPP-2026-12-09-24100`
- **Domain:** `Rings and Algebras, Degeneration & Orbit Rigidity (math.RA)`
- **Python Verifier (`-W error`):** [`verify_algebra_variety_orbit_rigidity.py`](./verify_algebra_variety_orbit_rigidity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=569aeb3cec77bc1e2cd08702551fc4ebc3e000c7c3428e277e4a33502ee58a10`
- **Lean 4.36.0 Module:** [`lean/AlgebraVarietyOrbitRigidity.lean`](./lean/AlgebraVarietyOrbitRigidity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rank-nullity semicontinuity duality, GL_n orbit dimension drop dim O(mu) > dim O(nu) under degeneration, and rigidity H^2=0 criterion.

- Verified 3 exact-integer rank-nullity semicontinuity, GL_3 orbit degeneration drop (7 -> 4), and quotient ideal codimension checks
- Formalized 20 Init-only Lean 4.36.0 theorems including rank_drop_iff_nullity_rise, proper_degen_orbit_drop, and rigidity_h2_zero_iff (ALL_ZERO_BAD)
