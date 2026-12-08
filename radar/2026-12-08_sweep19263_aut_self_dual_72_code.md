# Sweep #19263 — Bounding |Aut(C)| <= 2 for Any Binary Self-Dual [72,36,16] Code (`arXiv:2612.10610`, Cycle #1701)

- **Date:** 2026-12-08
- **Paper:** *The automorphism group of a self-dual [72, 36, 16] code has order at most 2*, `arXiv:2612.10610` (`Coding Theory, Finite Geometry & Combinatorics (cs.IT, math.CO)`)
- **Contribution:** [#17872 — `contributions/2026-12-08_aut_self_dual_72_code/NOTE.md`](../contributions/2026-12-08_aut_self_dual_72_code/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19293` | **Lemma ID:** `LEM-2026-12-08-333317060`
- **Verification:** **CLEAN PASS** — python -W error verify_aut_self_dual_72_code.py -> CHECKS=33/33, OVERALL: ALL PASS; lean -DwarningAsError=true AutSelfDual72Code.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `098e62d4303d1f413e87f134f5778f934ab43c0b8d2f7af419f6ab57db73fe81`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact MacWilliams-Gleason weight enumerator verification for extremal [72,36,16] codes (A_16=249849, total=2^36) and Type II bound d = 4*floor(n/24) + 4
Verified 120-vertex 1680-edge 28-regular triangular graph T(16), 14D quadratic form q(v) = (wt(v)/2) mod 2 polarization on E_16/<1_16>, and residual [56,21,16] dual weight bound >= 8
Formalized residual dimension arithmetic, Lemma 2.1(d) dual minimum weight >= 8 proof, complement mod-2 quadratic invariance, and T(16) parameters across 20 Lean 4.36.0 theorems
