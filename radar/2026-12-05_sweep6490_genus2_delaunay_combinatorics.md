# Sweep #6490 — Delaunay Combinatorics, Flip Orbits & Rank-6 Rigidity Of Genus-Two Surfaces (`arXiv:2611.18684`, Cycle #458)

- **Date:** 2026-12-05
- **Paper:** *Delaunay Combinatorics of the Moduli and Teichmuller Space of Closed Genus-Two Riemann Surfaces*, `arXiv:2611.18684` (`math.GT / math.CO`)
- **Contribution:** [#6277 — `contributions/2026-12-05_genus2_delaunay_combinatorics/NOTE.md`](../contributions/2026-12-05_genus2_delaunay_combinatorics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6515` | **Lemma ID:** `LEM-2026-12-05-333315818`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `83d34c28454dd0529c2c0d9ca834d91e888f2d234512946f338c43a20e790d19`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Recomputed from scratch all 195 labeled 6-vertex sphere triangulations (15 octahedral T_1 with Aut+=24, 180 stacked T_2 with Aut+=2) and verified the exact flip structure (12/12 of T_1 -> T_2; 1+4+7 split of T_2).
Certified exact Q-rank(A_1) = rank(A_2) = 6 in Fraction arithmetic and constructively via Nat matrix witnesses A_i*M_i^+ = A_i*M_i^- + 2*I_6 in zero-axiom Lean 4.36.0.
Reproduced at dart level the full 20-type Whitehead-move orbit (depth 6, (2,2,3,3,7,7)^x2 collision), 7-level contraction hierarchy [2,6,22,32,22,5,1]=90, and 280-type mixed vs 128-type pure-expansion regeneration closures plus 20 zero-axiom Lean theorems.
