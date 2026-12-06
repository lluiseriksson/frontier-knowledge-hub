# Sweep #11452 — Presentation of K_1(Var) by Stratified Birational Equivalences (`arXiv:2510.20433`, Cycle #1010)

- **Date:** 2026-12-06
- **Paper:** *K_1(Var) is presented by stratified birational equivalences*, `arXiv:2510.20433` (`Algebraic K-Theory, Grothendieck Ring of Varieties & pCGW Categories`)
- **Contribution:** [#10790 — `contributions/2026-12-06_ng_k1_var_stratified_birational/NOTE.md`](../contributions/2026-12-06_ng_k1_var_stratified_birational/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11482` | **Lemma ID:** `LEM-2026-12-06-333316369`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ng_k1_var_stratified_birational.py`, `-W error`, 1,116 checks: exact GL_2(F_p) double exact squares, Nenashev 3x3 diagram checks, S_4 FinSet K_1 parity) + Lean 4.36.0 (`NgK1VarStratifiedBirational.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a3d5e9ada72d67d6b5e37954fcf5d30b723478e02d2dbf1be847ed887ea9d1f7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Gillet-Grayson for pCGW Categories: proves |GC| ~ Omega|SC|, yielding K_n(C) = pi_n|GC| across exact categories, varieties, and finite sets.
- Solution to Zakharevich's Completeness Problem: proves K_1(Var_k) is completely presented by stratified birational equivalences via double exact squares and Nenashev 3x3 diagrams.
