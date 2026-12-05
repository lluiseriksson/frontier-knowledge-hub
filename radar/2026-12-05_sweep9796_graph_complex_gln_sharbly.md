# Sweep #9796 — Kontsevich Graph Complex & GL(n, Z) Homology via Sharbly Hopf Algebras (`arXiv:2610.12263`, Cycle #689)

- **Date:** 2026-12-05
- **Paper:** *The graph complex and the homology of the general linear groups revisited*, `arXiv:2610.12263` (`Algebraic K-Theory & Homological Algebra / Graph Complexes`)
- **Contribution:** [#9412 — `contributions/2026-12-05_graph_complex_gln_sharbly/NOTE.md`](../contributions/2026-12-05_graph_complex_gln_sharbly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9826` | **Lemma ID:** `LEM-2026-12-05-333316048`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_graph_complex_gln_sharbly.py`, `-W error`, 62 exact wheel-sharbly/Borel-Serre/BK(Z)-Betti checks, sha256 `e4ab22544a289c0931b62f584e581905c8c9cb78024f049d35f16f38cb2193b9`) + Lean 4.36.0 (`GraphComplexGlnSharbly.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e4ab22544a289c0931b62f584e581905c8c9cb78024f049d35f16f38cb2193b9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Sharbly Hopf algebra morphism (`Theorem thm:main 1`, `thm:PID lower`): maps `U^c G_0^+ -> B` via loop-edge adjacency matrices, sending odd wheel graphs `W_{2k+1}` non-trivially and surjecting `H_R x C -> Lambda_C(t) x T_C(s_3, s_5, ...)` for PIDs `R subset C`.
Computation of rational `K(Z)` (`Theorem thm:main 2`): proves `Phi: (U^c G_0^+, d + nabla) -> (B, d + D)` is a quasi-isomorphism of dg Hopf algebras whose homology is the free graded commutative algebra `Q[t, W_3, W_5, W_7, ...] ~= H_*(BK(Z); Q)` (`deg t = 1`, `deg W_n = 2n`).
Incidence sharbly & Poincare verification: `verify_graph_complex_gln_sharbly.py` confirms full-rank loop-edge sharbly matrices for `W_3`, `W_5`, `W_7` and exact `H_*(BK(Z); Q)` Betti numbers through degree `15` (`62` checks).
