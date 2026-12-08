# Sweep #19246 — Sharp Double-Exponential Tails, sqrt(3) Endpoint Law & exp(-eta) Parity Shift (`arXiv:2612.11338`, Cycle #1684)

- **Date:** 2026-12-08
- **Paper:** *Distribution of large character sums*, `arXiv:2612.11338` (`Analytic Number Theory, Dirichlet Characters & Fourier Analysis (math.NT)`)
- **Contribution:** [#17855 — `contributions/2026-12-08_large_character_sum_tails/NOTE.md`](../contributions/2026-12-08_large_character_sum_tails/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19276` | **Lemma ID:** `LEM-2026-12-08-333317043`
- **Verification:** **CLEAN PASS** — python -W error verify_large_character_sum_tails.py -> CHECKS=77/77, OVERALL: ALL PASS; lean -DwarningAsError=true LargeCharacterSumTails.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `ed6fa3cf3e718eb7967133700dd38a0209d2d7131489ee1dc96dbb28d9f8181c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Z[omega] Galois verification of sin(2*pi*a*n/3) = (sqrt(3)/2) * xi_3(a) * xi_3(n) and rational Fraction Euler-product filtering sum_{3 nmid n} 1/n = (2/3) * J_v
Exact Pólya partial-sum parity verification across primes q in 5..41 (even midpoint vanishing vs odd skew symmetry) plus exact Z[i] Parseval norm sum |S_chi(u)|^2 = 4u mod 5
Exact smooth-band partitioning (Lemma lem:band d=1, d=p, >=2 band primes) and rational Bessel I_0 vs cosh Taylor ordering alongside 20 Lean 4.36.0 theorems
