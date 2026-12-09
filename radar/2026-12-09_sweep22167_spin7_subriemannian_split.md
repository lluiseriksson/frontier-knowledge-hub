# Sweep #22167 — Step-2 Sub-Riemannian Structures on Spin 7-Manifolds and Orbifold Fibrations (`arXiv:2612.10867`, Cycle #2380)

- **Date:** 2026-12-09
- **Paper:** *Step-2 Sub-Riemannian Structures on Spin 7-Manifolds and Orbifold Fibrations*, `arXiv:2612.10867` (`Spin 7-Manifold Step-2 Sub-Riemannian Rank Split & Levi Bracket (math.DG)`)
- **Contribution:** [#20116 — `contributions/2026-12-09_spin7_subriemannian_split/NOTE.md`](../contributions/2026-12-09_spin7_subriemannian_split/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22197` | **Verifier SHA-256:** `d8a401ba2b04bd0f507449aa1e1825dc2b535a440475d4304f73ed272f40dfc4`
- **Verification:** **CLEAN PASS** — `python -W error verify_spin7_subriemannian_split.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Spin7SubRiemannianSplit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tangent-bundle rank-split, skew Levi bracket bilinearity, and positive horizontal metric checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spin7_surjects_fiber, leviPair_skew, and horizEnergy_scale_vel (ALL_ZERO_BAD)
