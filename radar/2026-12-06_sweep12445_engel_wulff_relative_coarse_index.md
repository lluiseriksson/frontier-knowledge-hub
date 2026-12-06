# Sweep #12445 — Engel-Wulff (arXiv:2506.14301): Relative Coarse Index & Submanifold PSC Obstructions (`arXiv:2506.14301`, Cycle #1113)

- **Date:** 2026-12-06
- **Paper:** *The relative index in coarse index theory and submanifold obstructions to uniform positive scalar curvature*, `arXiv:2506.14301` (`math.KT`)
- **Contribution:** [#11650 — `contributions/2026-12-06_engel_wulff_relative_coarse_index/NOTE.md`](../contributions/2026-12-06_engel_wulff_relative_coarse_index/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12475` | **Lemma ID:** `LEM-2026-12-06-333316472`
- **Verification:** **CLEAN PASS** — 18 zero-float Callias index, Clifford Bott, & Higson-ideal checks pass (SHA-256 `25cfa2d0a8f4a5554e567580482dbb66f66097d8f77969802b044d9113f467a7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact l^2(Z) Callias Fredholm null solutions with 2^{-|n|} decay and verified Gromov-Lawson relative index cocycle ind(D_1,D_2)+ind(D_2,D_3)=ind(D_1,D_3).
Verified exact Z-matrix Clifford generators for Cl_1, Cl_{0,1}, Cl_2, Cl_{0,2} in M_2(Z) and M_4(Z) plus Bott Thom involution V^2 = I_4 and Higson ideal A(U_bar, dU) closure.
Formalized 20 constructive Lean 4.36.0 theorems proving relative index cocycle/shift invariance, Clifford algebra squares/anticommutation, and Callias kink parity.
