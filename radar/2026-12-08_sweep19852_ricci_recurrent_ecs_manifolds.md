# Sweep #19852 — Ricci-recurrent ECS manifolds (`arXiv:2612.11391`, Cycle #1845)

- **Date:** 2026-12-08
- **Paper:** *Ricci-recurrent ECS manifolds*, `arXiv:2612.11391` (`Pseudo-Riemannian Geometry (math.DG)`)
- **Contribution:** [#18356 — `contributions/2026-12-08_ricci_recurrent_ecs_manifolds/NOTE.md`](../contributions/2026-12-08_ricci_recurrent_ecs_manifolds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19882` | **Verifier SHA-256:** `00ab5d04926a8de809215c499ff0d4ee352702bc53e3e02bd377f3259e976ec8`
- **Verification:** **CLEAN PASS** — `python -W error verify_ricci_recurrent_ecs_manifolds.py` -> `CHECKS=39`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RicciRecurrentEcsManifolds.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q rank-1 Schouten minor annihilation, first Bianchi identity, Kulkarni-Nomizu symmetries, and omega-scaled recurrence preservation
- Formalized 20 Init-only Lean 4.36.0 theorems for ECS fiber dimension bounds, rank-1 minor vanishing, wedge antisymmetry, and Bianchi identities (ALL_ZERO_BAD)
