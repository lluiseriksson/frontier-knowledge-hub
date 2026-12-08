# Sweep #18775 — Thin Flag Varieties & Fourier Algebra Isomorphism for Mirabolic Hecke Algebras (`arXiv:2612.10193`, Cycle #1658)

- **Date:** 2026-12-08
- **Paper:** *A new realization of mirabolic Hecke algebra*, `arXiv:2612.10193` (`Geometric Representation Theory, Hecke Algebras & Finite Flag Varieties (math.RT, math.QA)`)
- **Contribution:** [#17508 — `contributions/2026-12-08_mirabolic_hecke_thin_flags/NOTE.md`](../contributions/2026-12-08_mirabolic_hecke_thin_flags/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18805` | **Lemma ID:** `LEM-2026-12-08-333317017`
- **Verification:** **CLEAN PASS** — python -W error verify_mirabolic_hecke_thin_flags.py -> CHECKS=121/121, OVERALL: ALL PASS; lean -DwarningAsError=true MirabolicHeckeThinFlags.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `49389826c52606ea5f81a867fd9885966c363f8a03cdbd613a320d0bc4c6b7a3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact finite-field discrete Fourier isomorphism F_2: MH_2 -> E_2 over F_2^2 confirming inversion F_2^{-1} o F_2 = id and algebra homomorphism F_2(f * g) = F_2(f) diamond F_2(g)
Exhaustive enumeration of GF(4) thin flag varieties Z_{3, k} (k=0, 1, 2) checking exact convolution Hecke quadratic T_i^2 = (q-1)T_i + qI, braid T_1 T_2 T_1 = T_2 T_1 T_2, and idempotents P_j
Verification of Wan's defining MH_2 relations on complete-flag operators at v=2, 3 and Lean 4.36.0 proofs of dim MH_n = sum C(n,k)^2 k! and Fock space dim = (r+1)^n
