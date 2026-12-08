# Sweep #18218 — Optimal Virtual Derived Length of Birational Polycyclic Groups (`arXiv:2612.09199`, Cycle #1546)

- **Date:** 2026-12-08
- **Paper:** *On polycyclic groups of birational automorphisms: the optimal bound*, `arXiv:2612.09199` (`Algebraic Geometry & Group Theory / Birational Automorphisms & Cremona Groups (math.AG, math.GR)`)
- **Contribution:** [#17046 — `contributions/2026-12-08_polycyclic_birational_derived_length/NOTE.md`](../contributions/2026-12-08_polycyclic_birational_derived_length/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18248` | **Lemma ID:** `LEM-2026-12-08-333316905`
- **Verification:** **CLEAN PASS** — python -W error verify_polycyclic_birational_derived_length.py -> CHECKS=164/164, OVERALL: ALL PASS; lean -DwarningAsError=true PolycyclicBirationalDerivedLength.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `070c7d40fc208e7d611c05b1b3d1727029aba0022c6b376c9ad161e77c5ca17c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Tightens vdl(G) <= 2*dim(X) to the exact optimal bound vdl(G) <= dim(X) + 1 (and vdl(N) <= dim(X) for nilpotent subgroups) in every positive dimension d >= 1
Exact Z[1 + sqrt(2)] Pell-unit arithmetic verification of explicit sharpness groups G_d = N_d >< <diag> < Aut(A^d) using weight gap w_i - sum_{j<i} w_j = 1 (w_i = 2^{i-1})
Exact composition verification of iterated commutator shear tower T_i^{(r+1)} = [T_i^{(r)}, T_{r+1}^{(r)}] producing nontrivial translation x_d -> x_d + t^{2^{d-1}} in H^{(d)}
