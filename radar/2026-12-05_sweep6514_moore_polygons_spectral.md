# Sweep #6514 — Moore Polygons & Spectral Moore Bounds (`arXiv:2512.09680`, Cycle #482)

- **Date:** 2026-12-05
- **Paper:** *The non-existence of some Moore polygons and spectral Moore bounds*, `arXiv:2512.09680` (`math.CO / spectral-graph-theory`)
- **Contribution:** [#6301 — `contributions/2026-12-05_moore_polygons_spectral/NOTE.md`](../contributions/2026-12-05_moore_polygons_spectral/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6539` | **Lemma ID:** `LEM-2026-12-05-333315842`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `1423ea4bd5cde1f24217036c438b3b5d73615e4735aecaf424f000469d269daa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Solved Theorem 2.2/2.3 Diophantine reductions cleanly and verified quotient interlacing bounds over exact rationals for v(4,sqrt(2))=14 and v(5,sqrt(5)-1)=16.
Built folded 5-cube, co-Heawood, and Cay(Z_10,{1,2,5,8,9}) adjacency matrices and matched exact Faddeev-LeVerrier characteristic polynomials.
Audited Prop 6.2 line 1185 omitted alpha factor vs line 1211 (plus line 834 inline todo comment confirming row sums = 4) and proved 20 zero-axiom Lean 4.36.0 theorems.
