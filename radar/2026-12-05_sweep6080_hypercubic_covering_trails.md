# Sweep #6080 — Hypercubic Covering Trails: Capacity Bounds And h(4,3) = 23 Optimum (`arXiv:2611.28108`, Cycle #450)

- **Date:** 2026-12-05
- **Paper:** *Covering hypercubic grids by polygonal trails: capacity bounds and the optimum for P(4,3)*, `arXiv:2611.28108` (`math.CO`)
- **Contribution:** [#5904 — `contributions/2026-12-05_hypercubic_covering_trails/NOTE.md`](../contributions/2026-12-05_hypercubic_covering_trails/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6105` | **Lemma ID:** `LEM-2026-12-05-333315810`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `89d6274211012571abbb0dd8dab293cc438f3f7cd42c11a6f7c4528ee8373ae8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked in exact Q that Figure 1's 22-segment trail visits 63/64 points of P(4,3) omitting only (3,0,1) while Figure 2's 23-segment trail in [0,4]^3 covers all 64/64 points with 23 pairwise distinct supporting lines.
Scanned all 625 matrices over {-2..2}^4 confirming 80 nonzero multiples of 3 (24 for +3,-3 and 16 for +6,-6) decomposed cleanly into 6 disjoint symmetry orbits of sizes [16,16,8,16,16,8].
Verified Appendix B's large-grid counterexample: N_diag=998244, N_bdry=313600, ceil(31922438120/7960) = 4010357 > 4005995 (+4362 gap), plus 20 zero-axiom Lean 4.36.0 theorems.
