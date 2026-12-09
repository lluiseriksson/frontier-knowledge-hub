# Motivic polynomiality and elliptic Hall operators for plane branches (`arXiv:2612.10126`)

- **Cycle:** `#2684` | **Contrib:** `#21919` | **Sweep:** `#24250`
- **Opportunity ID:** `OPP-2026-12-09-24155`
- **Domain:** `Algebraic Geometry & Representation Theory, Plane Branches & Elliptic Hall Algebras (math.AG, math.RT)`
- **Python Verifier (`-W error`):** [`verify_motivic_plane_branch_quot.py`](./verify_motivic_plane_branch_quot.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=be1989350dc32805142589492753f32f14e4525bf5031ad7b7315ccf41edcd31`
- **Lean 4.36.0 Module:** [`lean/MotivicPlaneBranchQuot.lean`](./lean/MotivicPlaneBranchQuot.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies motivic polynomial degree deg_T P_{ms,n} = n*delta(ms), leading monomial Q^{n^2*delta}, and Quot denominator series inversion.

- Verified 3 exact-integer cusp/torus-knot Quot rational series P_{ms,n}(Q=2, T) / prod_{i<n} (1 - Q^i T) truncation identities
- Formalized 20 Init-only Lean 4.36.0 theorems including deg_t_linear_in_rank, lead_q_exp_ge_deg_t, and lead_q_exp_superadditive (ALL_ZERO_BAD)
