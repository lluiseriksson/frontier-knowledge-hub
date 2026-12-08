# Sweep #18776 — Classification of POE-Equivalent Semidirect Products Across Coprime Orders p^2q, pq^2 & F_p^n x Z_q (`arXiv:2612.10812`, Cycle #1659)

- **Date:** 2026-12-08
- **Paper:** *Non-Isomorphic Groups with Isomorphic Prime Order Element Graphs*, `arXiv:2612.10812` (`Algebraic Graph Theory, Finite Group Recognition & Semidirect Products (math.GR, math.CO)`)
- **Contribution:** [#17509 — `contributions/2026-12-08_poe_equivalent_finite_groups/NOTE.md`](../contributions/2026-12-08_poe_equivalent_finite_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18806` | **Lemma ID:** `LEM-2026-12-08-333317018`
- **Verification:** **CLEAN PASS** — python -W error verify_poe_equivalent_finite_groups.py -> CHECKS=2625/2625, OVERALL: ALL PASS; lean -DwarningAsError=true PoeEquivalentFiniteGroups.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `329662ebd4052230514e16fdd7e4c25fc54a59026e67bd1f018aab19210470d9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive 63-vertex Cayley-table verification of non-isomorphic POE-equivalent pair Z_7 x_{lam=2} Z_9 vs Z_7 x Z_9 matching all 1953 edges via Manna's bijection Phi(a, k) = (alpha(k)^{-5}a, k)
Exhaustive 147-element product-table verification at order 3 * 7^2 contrasting G1 = F_7^2 x_{diag(2,2)} Z_3 (8 normal order-7 lines) vs G2 = F_7^2 x_{diag(2,4)} Z_3 (2 normal lines) matching K_{147} - M_{73}
Constructive Lean 4.36.0 proofs of odd-order prime-element edge count 2k^2, half-exponent identity 2*h = |K|+1, and max-degree separation at order p*q^2 when p does not divide q-1
