# Sweep #19260 — Proof of Rota's Basis Conjecture in Prime Dim/Char p, Signed GCD & Rank Oracle K(n) (`arXiv:2612.11136`, Cycle #1698)

- **Date:** 2026-12-08
- **Paper:** *Rota's basis conjecture in dimension and characteristic p*, `arXiv:2612.11136` (`Combinatorics, Linear Algebra & Matroid Theory (math.CO, math.NT)`)
- **Contribution:** [#17869 — `contributions/2026-12-08_rota_prime_characteristic_basis/NOTE.md`](../contributions/2026-12-08_rota_prime_characteristic_basis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19290` | **Lemma ID:** `LEM-2026-12-08-333317057`
- **Verification:** **CLEAN PASS** — python -W error verify_rota_prime_characteristic_basis.py -> CHECKS=60/60, OVERALL: ALL PASS; lean -DwarningAsError=true RotaPrimeCharacteristicBasis.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `68b0e1018bd1da6e63ef68f7573375d479345eafff22e0b66f1d7e47d856e7ae`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact F_2 and F_3 determinant identity checks verifying Theorem 3.1 P_a(A) = (-1)^{(p+1)/2} prod det(A_i) (mod p) across all prescribed mark tuples a in [p]^{p-1} and invertible cofactor matrices H_sigma
Exact verification of Theorem C signed 1-factorization gcd divisibility thresholds (l | g_r iff r >= 2l-1, l^2 | g_r iff r >= 3l-2 or (2,3)) matching (g_3,g_4,g_5)=(4,8,384) and Theorem D oracle K(2m+1)=m+1
Formalized odd/even rank-oracle gap equality, prime-square divisibility cutoffs, and odd-prime sign parity across 20 Lean 4.36.0 theorems
