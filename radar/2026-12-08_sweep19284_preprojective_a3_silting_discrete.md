# Sweep #19284 — Silting-Discreteness of Pi(A_3), Explicit Endomorphism Algebras & Non-Weakly Symmetric Bounds (`arXiv:2612.10471`, Cycle #1722)

- **Date:** 2026-12-08
- **Paper:** *The preprojective algebra of type A_3 is silting-discrete*, `arXiv:2612.10471` (`Representation Theory, Derived Categories & Silting Theory (math.RT)`)
- **Contribution:** [#17893 — `contributions/2026-12-08_preprojective_a3_silting_discrete/NOTE.md`](../contributions/2026-12-08_preprojective_a3_silting_discrete/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19314` | **Lemma ID:** `LEM-2026-12-08-333317081`
- **Verification:** **CLEAN PASS** — python -W error verify_preprojective_a3_silting_discrete.py -> CHECKS=26/26, OVERALL: ALL PASS; lean -DwarningAsError=true PreprojectiveA3SiltingDiscrete.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `cf1921f62906628250e200aa1107bfc91a54c2b7829ba7963ed2a2bd640fb4cc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed explicit 10x10 integer representation of Pi(A_3) = kQ / <a*a*, a*a - b*b*, b*b>, verifying all preprojective relations, symmetric Cartan matrix sum 10 = n(n+1)(n+2)/6, and Example 2.1 complex d^2 = 0
Verified classification contrasting silting-discrete types (A_2, A_3, D_{2m}, E_7, E_8) against non-silting-discrete non-weakly symmetric types (A_{n>=4}, D_{2m+1}, E_6) and Nakayama involution nu(i) = 4 - i
Formalized Pi(A_3) dimension formula, Nakayama involution on {1,2,3}, depth-3 branching 3^3 = 27, and D_{2m+1} / A_{n>=4} exclusion bounds across 20 Lean 4.36.0 theorems
