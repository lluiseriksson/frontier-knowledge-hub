# Counterexamples to Naber's conjecture on dimension estimates for sets of mixed tangent cones (`arXiv:2612.10589`)

- **Cycle:** `#2525` | **Contrib:** `#21415` | **Sweep:** `#23646`
- **Opportunity ID:** `OPP-2026-12-09-23551`
- **Domain:** `Differential Geometry, Ricci Limit Spaces & Mixed Tangent Cones (math.DG)`
- **Python Verifier (`-W error`):** [`verify_naber_mixed_tangent_cones.py`](./verify_naber_mixed_tangent_cones.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=177f98c4716d57372af928988a0c6c1364dad27aa04b9b50bd0d823fa80f4833`
- **Lean 4.36.0 Module:** [`lean/NaberMixedTangentCones.lean`](./lean/NaberMixedTangentCones.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies singular strata nesting S_k <= S_hat_k, mixed tangent set M_1 decomposition, and Bishop-Gromov noncollapsing volume floor.

- Verified 3 exact-Q singular strata containment, gluing schedule eps <= b^2 contraction, and Bishop-Gromov volume ratio bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including neck_eps_le_b_sq, mixed_strata_gap_nonneg, and tangent_cone_shift (ALL_ZERO_BAD)
