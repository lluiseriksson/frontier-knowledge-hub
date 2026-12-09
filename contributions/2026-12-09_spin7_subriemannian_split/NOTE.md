# Step-2 Sub-Riemannian Structures on Spin 7-Manifolds and Orbifold Fibrations (`arXiv:2612.10867`)

- **Cycle:** `#2380` | **Contrib:** `#20116` | **Sweep:** `#22167`
- **Opportunity ID:** `OPP-2026-12-09-22197`
- **Domain:** `Spin 7-Manifold Step-2 Sub-Riemannian Rank Split & Levi Bracket (math.DG)`
- **Python Verifier (`-W error`):** [`verify_spin7_subriemannian_split.py`](./verify_spin7_subriemannian_split.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d8a401ba2b04bd0f507449aa1e1825dc2b535a440475d4304f73ed272f40dfc4`
- **Lean 4.36.0 Module:** [`lean/Spin7SubRiemannianSplit.lean`](./lean/Spin7SubRiemannianSplit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Spin 7-manifold TM = D (+) V rank-4/rank-3 split with 2*3 <= C(4,2)*2 = 12 surjectivity, skew Levi bracket, and nonnegative horizontal energy.

- Verified 3 exact-Q tangent-bundle rank-split, skew Levi bracket bilinearity, and positive horizontal metric checks
- Formalized 20 Init-only Lean 4.36.0 theorems including spin7_surjects_fiber, leviPair_skew, and horizEnergy_scale_vel (ALL_ZERO_BAD)
