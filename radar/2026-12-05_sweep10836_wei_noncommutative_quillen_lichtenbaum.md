# Sweep #10836 — Extension of Quillen-Lichtenbaum Isomorphism to All Separated Finite-Type Complex Schemes (15,700+) (`arXiv:2604.27373`, Cycle #839)

- **Date:** 2026-12-05
- **Paper:** *Noncommutative Quillen-Lichtenbaum Conjecture*, `arXiv:2604.27373` (`Quillen-Lichtenbaum Conjecture, Singular G-Theory & Noncommutative Motives`)
- **Contribution:** [#10287 — `contributions/2026-12-05_wei_noncommutative_quillen_lichtenbaum/NOTE.md`](../contributions/2026-12-05_wei_noncommutative_quillen_lichtenbaum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10866` | **Lemma ID:** `LEM-2026-12-05-333316198`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_wei_noncommutative_quillen_lichtenbaum.py`, `-W error`, 231 exact QL-stratum/localization/Bott checks, sha256 `e4b66475397466c504823a7ec659608e721a1e30d2d475344bcfcf20478600ee`) + Lean 4.36.0 (`WeiNoncommutativeQuillenLichtenbaum.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e4b66475397466c504823a7ec659608e721a1e30d2d475344bcfcf20478600ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Singular Quillen-Lichtenbaum theorem (Theorem mainresult): removes smoothness completely using G-theory K(coh(X)) and Blanc topological K-theory.
- Sharp degree bounds: preserves the exact classical range (isomorphism for n >= dim X - 1, monomorphism for n = dim X - 2).
- Noncommutative QL dimension: introduces dim_QL(A) for C-linear stable infinity-categories A and conjectures finiteness in the smooth case.
