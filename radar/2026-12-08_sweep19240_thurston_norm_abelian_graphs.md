# Sweep #19240 — L^2-Polytope Thurston Seminorm, Splitting Complexity & Davis-Leary RAAG Euler Identities (`arXiv:2612.08588`, Cycle #1678)

- **Date:** 2026-12-08
- **Paper:** *Thurston Norm for Graphs of Free Abelian Groups and RAAGs*, `arXiv:2612.08588` (`Geometric Group Theory, L^2-Invariants & Low-Dimensional Topology (math.GR, math.GT)`)
- **Contribution:** [#17849 — `contributions/2026-12-08_thurston_norm_abelian_graphs/NOTE.md`](../contributions/2026-12-08_thurston_norm_abelian_graphs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19270` | **Lemma ID:** `LEM-2026-12-08-333317037`
- **Verification:** **CLEAN PASS** — python -W error verify_thurston_norm_abelian_graphs.py -> CHECKS=160/160, OVERALL: ALL PASS; lean -DwarningAsError=true ThurstonNormAbelianGraphs.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `1ba0a9304991fe1967fdedfcd297d2451bb35b4697a5045f4888905fa4079761`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact L^2-polytope thickness verification for Baumslag-Solitar groups BS(m,n) and cyclic amalgams <a,b|a^m=b^n> ((mn-m-n)/gcd(m,n)), matching Seifert surface 2g-1 for coprime torus knot groups
Exact rational RREF simplicial homology check of Davis-Leary formula b_p^{(2)}(A_L)=tilde_b_{p-1}(L) and chi(A_L)=1-chi(L) across C_4, C_5, K_4, octahedron S^2, K_{3,3}, and wedges
Verification of 3D L^2-polytope seminorm triangle inequality, Aut(G)-invariance, and single-vertex Euler balance chi(X_v)=sum chi(X_e) alongside 20 Lean 4.36.0 theorems
