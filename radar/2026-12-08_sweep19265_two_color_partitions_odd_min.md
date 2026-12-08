# Sweep #19265 — Combinatorial Positivity & Sign-Reversing Involutions for Two-Color Odd-Min Partitions (`arXiv:2612.10649`, Cycle #1703)

- **Date:** 2026-12-08
- **Paper:** *Combinatorial Properties of Two-Color Partitions Whose Smallest Part Is Odd*, `arXiv:2612.10649` (`Enumerative Combinatorics & q-Series Partitions (math.CO, math.NT)`)
- **Contribution:** [#17874 — `contributions/2026-12-08_two_color_partitions_odd_min/NOTE.md`](../contributions/2026-12-08_two_color_partitions_odd_min/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19295` | **Lemma ID:** `LEM-2026-12-08-333317062`
- **Verification:** **CLEAN PASS** — python -W error verify_two_color_partitions_odd_min.py -> CHECKS=224/224, OVERALL: ALL PASS; lean -DwarningAsError=true TwoColorPartitionsOddMin.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `d93432c38de9ca67099c84ecec8043fbc3fa0210f6ab3d1ef76048aca3c0221d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Cross-validated exact two-color partition enumeration against infinite-product q-series up to n=28, confirming C'(k,1,n) > 0, A(k,1,n) >= n, B(k,m,n) >= n-m+1, and sharp C'(2,3,n)/C'(2,2,n) positivity thresholds
Verified B(k,m,n) monotonicity in k and Theorem 2.2 q^2-multinomial coefficient nonnegativity across distinct-even shift families C_{a,b,c}(k)
Formalized refined q-exponent shift formula 1+a+b+2kc+c(c-1), sign-reversing involution pairing (-1)^e + (-1)^{e+1} = 0, and even distinctness parity across 20 Lean 4.36.0 theorems
