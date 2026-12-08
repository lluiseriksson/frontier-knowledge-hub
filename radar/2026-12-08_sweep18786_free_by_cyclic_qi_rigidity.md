# Sweep #18786 — Negative Resolution of QI Rigidity for Free-by-Cyclic Groups via Slope-Dominant Shears (`arXiv:2612.10791`, Cycle #1669)

- **Date:** 2026-12-08
- **Paper:** *Free-by-cyclic groups are not quasi-isometrically rigid*, `arXiv:2612.10791` (`Geometric Group Theory, Free-by-Cyclic Groups & Bass-Serre Theory (math.GR)`)
- **Contribution:** [#17519 — `contributions/2026-12-08_free_by_cyclic_qi_rigidity/NOTE.md`](../contributions/2026-12-08_free_by_cyclic_qi_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18816` | **Lemma ID:** `LEM-2026-12-08-333317028`
- **Verification:** **CLEAN PASS** — python -W error verify_free_by_cyclic_qi_rigidity.py -> CHECKS=123/123, OVERALL: ALL PASS; lean -DwarningAsError=true FreeByCyclicQiRigidity.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `12d73c4f917631a32a500183e04c24b3bee2c27490fd5237d169207da9c8d2d7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact GL_2(Z) matrix verification of HNN gluing A_k = [[1,-k],[0,1]], shear tau_r, and regluing B = tau_1 A_1 = [[1,-1],[-1,2]] (det=1, B_{22}=2 blocking free-by-cyclic structure)
Free-group F(b_1, b_2, s) exact word reduction verifying linear monodromy length |varphi_k^n(s)| = 4|k|n + 1 and redundant relator invariance t(s^{-1} c s)t^{-1} = s^{-1} c s
Exact Q check of Definition defn:dominant slope-dominance gap |n_{ec}/m_{ec}| = r+1 > 1 across shears alongside 20 Init-only Lean 4.36.0 theorems
