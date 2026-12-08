# Sweep #18764 — Arbitrary Grid-Subdivision Explosion in Partial 2-Trees vs Constant tw <= 6 for 2-Trees (`arXiv:2612.10936`, Cycle #1647)

- **Date:** 2026-12-08
- **Paper:** *Treewidth Explodes in Upward Planar Triangulations*, `arXiv:2612.10936` (`Graph Drawing, Computational Complexity & Structural Treewidth (cs.CG, cs.CC, math.CO)`)
- **Contribution:** [#17497 — `contributions/2026-12-08_upward_planar_triangulation_treewidth/NOTE.md`](../contributions/2026-12-08_upward_planar_triangulation_treewidth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18794` | **Lemma ID:** `LEM-2026-12-08-333317006`
- **Verification:** **CLEAN PASS** — python -W error verify_upward_planar_triangulation_treewidth.py -> CHECKS=138/138, OVERALL: ALL PASS; lean -DwarningAsError=true UpwardPlanarTriangulationTreewidth.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `021d0f9fe280766f91e5aada143f25f57629ebf9f584c511443d2ef661c621b1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact structural dichotomy check contrasting Biedl-Velazquez undirected bound max(3, k) with upward partial 2-trees D_k forcing >= k x k grid subdivisions (unbounded tw >= k)
Exact check of upward 2-tree & outerplanar constant triangulation cap tw <= 6 (vs lower bound 4) and unique-source/sink st-graph bound tw <= k + 1
Constructive Euler planar triangulation (3n - 6 edges, 2n - 4 faces) & outerplanar augmentation gap (n - 3 chords) proofs in Init-only Lean 4
