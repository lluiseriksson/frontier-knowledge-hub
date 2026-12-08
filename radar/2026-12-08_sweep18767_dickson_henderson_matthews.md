# Sweep #18767 — Henderson-Matthews Dickson E_k Permutation Conjecture Proved for Relative Cubic q = r^3 (`arXiv:2612.10608`, Cycle #1650)

- **Date:** 2026-12-08
- **Paper:** *Proof of the Henderson-Matthews Conjecture for Dickson Polynomials of the Second Kind in the Relative Cubic Case*, `arXiv:2612.10608` (`Finite Fields, Permutation Polynomials & Relative Cubic Algebraic Torus (math.NT, math.CO)`)
- **Contribution:** [#17500 — `contributions/2026-12-08_dickson_henderson_matthews/NOTE.md`](../contributions/2026-12-08_dickson_henderson_matthews/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18797` | **Lemma ID:** `LEM-2026-12-08-333317009`
- **Verification:** **CLEAN PASS** — python -W error verify_dickson_henderson_matthews.py -> CHECKS=466/466, OVERALL: ALL PASS; lean -DwarningAsError=true DicksonHendersonMatthews.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `ab5822ef709c3abc7832254565f3715c3460e20187454a36f938bd0487ae03c1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive exact finite-field arithmetic over F_27 = F_3^3 and F_125 = F_5^3 confirming bijection of E_k(X, a) across all 4 compatible CRT exponent classes mod (q-1, q+1)
Exhaustive quadratic-torus F_729 = F_27[U]/(U^2-a) verification of Lemma lem:quotient Phi(z) orbit bijection onto S_27 and Lemma lem:square E_{N-1}(x,a)^2 = a^{N-1} P_N(z)
Constructive Init-only Lean 4.36.0 proofs of (r-1)(r^2+r+1)+1 = r^3, (r+1)(r^2-r+1) = r^3+1, parity compatibility mod 2, and odd-coset partition |C_-|+|C_+| = q
