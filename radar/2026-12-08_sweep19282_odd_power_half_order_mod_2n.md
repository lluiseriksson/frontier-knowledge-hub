# Sweep #19282 — Odd-Base Congruences Mod 2^n & Cyclotomic Vanishing of Exponential Sums (`arXiv:2612.10539`, Cycle #1720)

- **Date:** 2026-12-08
- **Paper:** *On some congruence with applications to exponential sums, II*, `arXiv:2612.10539` (`Elementary & Analytic Number Theory (math.NT)`)
- **Contribution:** [#17891 — `contributions/2026-12-08_odd_power_half_order_mod_2n/NOTE.md`](../contributions/2026-12-08_odd_power_half_order_mod_2n/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19312` | **Lemma ID:** `LEM-2026-12-08-333317079`
- **Verification:** **CLEAN PASS** — python -W error verify_odd_power_half_order_mod_2n.py -> CHECKS=621/621, OVERALL: ALL PASS; lean -DwarningAsError=true OddPowerHalfOrderMod2n.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `883ef77fcf71df8c88d64c5401ef2fad9007128fdccc3eeb538c008f9794ab31`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive verification across 3 <= n <= 7 and all odd g in [-63, 63] \ {+-1} of Theorem 2.6 trichotomy for g^{omega_g(2^n)/2} mod 2^n and Theorem 2.7 2-adic order formula
Verified erratum counterexample (g, n) = (7, 4) giving omega_7(16) = 2 != 4 * omega_7(4) = 8 alongside exact Q[zeta_{2^n}] vanishing of complete exponential sums
Formalized Lemma 2 modular square expansion, odd-square parity, order-halving powers of 2, and half-order cancellation across 20 Lean 4.36.0 theorems
