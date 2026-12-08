# Sweep #18789 — Lower Bound n > 5*10^{65319}, O(sqrt(x)) Giuga Count & k-Dense Divisor Certificates (`arXiv:2612.08266`, Cycle #1672)

- **Date:** 2026-12-08
- **Paper:** *Size and counting bounds for Giuga's primality conjecture*, `arXiv:2612.08266` (`Analytic & Computational Number Theory, Primality & Carmichael Numbers (math.NT)`)
- **Contribution:** [#17522 — `contributions/2026-12-08_giuga_primality_size_counting/NOTE.md`](../contributions/2026-12-08_giuga_primality_size_counting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18819` | **Lemma ID:** `LEM-2026-12-08-333317031`
- **Verification:** **CLEAN PASS** — python -W error verify_giuga_primality_size_counting.py -> CHECKS=41/41, OVERALL: ALL PASS; lean -DwarningAsError=true GiugaPrimalitySizeCounting.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `54413c85afc488df42da7845f9269de06e4ed231c5307ad445b195baee38b6d7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of weak Giuga numbers {30, 858, 1722, 66198}, integral sums v = sum 1/p - 1/n in Z_{>0}, and Lemma lem:densediv k-dense divisor coverage
Direct modular verification of Eq. (eq:local) over Carmichael numbers (561, 1105) and 4 | n zero-pairing congruences
Exact normality and CRT lift verification for Theorem thm:below modulus 144 * A^2 (A = 146965) alongside 20 constructive Lean 4.36.0 theorems
