# Ricci-recurrent ECS manifolds (`arXiv:2612.11391`)

- **Cycle:** `#1845` | **Contrib:** `#18356` | **Sweep:** `#19852`
- **Opportunity ID:** `OPP-2026-12-08-19882`
- **Domain:** `Pseudo-Riemannian Geometry (math.DG)`
- **Python Verifier (`-W error`):** [`verify_ricci_recurrent_ecs_manifolds.py`](./verify_ricci_recurrent_ecs_manifolds.py) — `CHECKS=39`, `OVERALL: ALL PASS`, `CERT_SHA256=00ab5d04926a8de809215c499ff0d4ee352702bc53e3e02bd377f3259e976ec8`
- **Lean 4.36.0 Module:** [`lean/RicciRecurrentEcsManifolds.lean`](./lean/RicciRecurrentEcsManifolds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves type-(II) ECS curvature rank bounds (rank rho <= 2), rank-1 Schouten annihilation R(v,.,.,.)=0, and rank-2 submersion pi : M -> Y to 3D tangent Killing spaces.

- Verified exact Q rank-1 Schouten minor annihilation, first Bianchi identity, Kulkarni-Nomizu symmetries, and omega-scaled recurrence preservation
- Formalized 20 Init-only Lean 4.36.0 theorems for ECS fiber dimension bounds, rank-1 minor vanishing, wedge antisymmetry, and Bianchi identities (ALL_ZERO_BAD)
