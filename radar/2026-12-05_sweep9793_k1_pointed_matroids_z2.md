# Sweep #9793 — First Algebraic K-Theory Group of Pointed Matroids K_1(Mat_*) ~= Z/2Z (`arXiv:2610.15551`, Cycle #686)

- **Date:** 2026-12-05
- **Paper:** *K_1 of Matroids*, `arXiv:2610.15551` (`Algebraic K-Theory & Combinatorics / Proto-Exact Categories`)
- **Contribution:** [#9409 — `contributions/2026-12-05_k1_pointed_matroids_z2/NOTE.md`](../contributions/2026-12-05_k1_pointed_matroids_z2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9823` | **Lemma ID:** `LEM-2026-12-05-333316045`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_k1_pointed_matroids_z2.py`, `-W error`, 1164 exact spectral/flag/uniform-matroid checks, sha256 `9eb293d5a181a5e67dad2e7f2636240fbf65b5bbb442d039d85d697e57c2d96c`) + Lean 4.36.0 (`K1PointedMatroidsZ2.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9eb293d5a181a5e67dad2e7f2636240fbf65b5bbb442d039d85d697e57c2d96c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Answer to Jun-Sistko-Wright (`Theorem main result`): proves `K_1(Mat_*) = pi_2(X) ~= Z/2Z ~= pi_1(S)`, showing that in degree 1 pointed matroid `K`-theory contains no torsion beyond the first stable stem.
Geometric realization `E^2_{2,0}` generator (`Theorem E20`): shows `phi([M; A]) = rk_M(A) * |E~(M) \ A|` vanishes identically on `im(d^1_{3,0})` (`1164` exact `U_{r,n}` flag checks) and evaluates to `1` on `x_0 = [U_{0,1} (+) U_{1,1}; {f}] - [U_{0,1} (+) U_{1,1}; {e}]`.
Free coextension stabilization (`Lemma basic contr comp`): `M |-> M x t` preserves nullity `|E~| - rk`, allowing class reduction to free pointed matroids (`FinSet_*`) and motivating Conjecture `K(Mat_*) ~= HZ v S`.
