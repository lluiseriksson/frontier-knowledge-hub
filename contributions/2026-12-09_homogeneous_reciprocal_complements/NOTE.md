# The homogeneous and linear reciprocal complements of K[x,y] (`arXiv:2612.09878`)

- **Cycle:** `#2797` | **Contrib:** `#23187` | **Sweep:** `#25698`
- **Opportunity ID:** `OPP-2026-12-09-25603`
- **Domain:** `Commutative Algebra, Homogeneous Reciprocal Complements of K[x,y] (math.AC)`
- **Python Verifier (`-W error`):** [`verify_reciprocal_complements.py`](./verify_reciprocal_complements.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5f54a9471c2c19f2d8c38b532620caf35d221e91b730ad03729bd06f0e12468b`
- **Lean 4.36.0 Module:** [`lean/HomogeneousReciprocalComplements.lean`](./lean/HomogeneousReciprocalComplements.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies valuation degree gaps [6, 0, 15], fraction saturation multiplicativity (11808/27125), and linear form substitution (473/192).

- Verified 3 exact-Q suites covering valuation degree differences, bivariate reciprocal fraction closure, and linear form polynomial expansions
- Formalized 20 Init-only Lean 4.36.0 theorems including valInv_gap_from_vf, valQuot_add_deg, and homogPoly3_scale (ALL_ZERO_BAD)
