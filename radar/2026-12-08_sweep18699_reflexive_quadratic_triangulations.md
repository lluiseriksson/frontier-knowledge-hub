# Sweep #18699 — Zero Cubic-Excess Height Certificates & Dim <= 9 Smooth Reflexive Settlement (`arXiv:2612.09770`, Cycle #1582)

- **Date:** 2026-12-08
- **Paper:** *Quadratic triangulations of smooth reflexive polytopes*, `arXiv:2612.09770` (`Toric Geometry, Lattice Polytopes & Grobner Bases (math.CO, math.AG)`)
- **Contribution:** [#17432 — `contributions/2026-12-08_reflexive_quadratic_triangulations/NOTE.md`](../contributions/2026-12-08_reflexive_quadratic_triangulations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18729` | **Lemma ID:** `LEM-2026-12-08-333316941`
- **Verification:** **CLEAN PASS** — python -W error verify_reflexive_quadratic_triangulations.py -> CHECKS=21/21, OVERALL: ALL PASS; lean -DwarningAsError=true ReflexiveQuadraticTriangulations.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `688d5da7c9649950a559026eab8134a58d73464cdcd5db42fd98fc3999aff26b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification on 2D smooth reflexive lattice polytopes constructing minimum height graphs G_h with n_b >= 1 and zero cubic excess e(G_h) = 0
Exact Proposition prop:certificate verification checking unit normalized simplex determinants and strict exterior lifts h(a) - l_{sigma,h}(a) >= 1
Exact verification of Birkhoff B_3 K_6 complete edge graph obstruction (Prop prop:dicing) and Table 2 tallies (749,892 dim-8; 8,229,721 dim-9)
