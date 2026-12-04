# Sweep #5202 — Selforthogonal Algebras (`arXiv:2612.05307`, Cycle #391)

- **Date:** 2026-12-04
- **Paper:** *Selforthogonal algebras*, `arXiv:2612.05307` (`math.RT`)
- **Contribution:** [#5057 — `contributions/2026-12-04_selforthogonal_algebras/NOTE.md`](../contributions/2026-12-04_selforthogonal_algebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5227` | **Lemma ID:** `LEM-2026-12-04-333315751`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float Python verifier (`OVERALL: ALL PASS`) (SHA-256 `17f2a2f8b7b6f93a2363ab1a0e7073db84fcf993fc6479f1cc88dcb00667f522`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively tested all 155 connected Kupisch sequences across n=2..4 (80 finite global dimension, 30 selforthogonal) with exact uniserial Ext^r dimensions and verified 100% agreement with gldim(A) < 2 Mag(A) and gldim(A) <= n - 1.
- Replicated worked examples [2,3,2,3] (Mag=2, gldim=2, all 10 indecomposables q_A=1), [4,3,2,3] (Mag=1, gldim=3, I(2) selforthogonal while S(2) gives Ext^3 != 0), and [2,2] (bricks with infinite gldim and Ext^2(S(1),S(1)) = 1).
- Verified exact Fraction Cartan matrix inversions, resolution quiver weight w(C) = 1, Euler quadratic polarization q_A(m-2b) = 2q_A(m-b) + 2q_A(b) - q_A(m), and 11 preprojective roots of the Kronecker Schurian obstruction.
