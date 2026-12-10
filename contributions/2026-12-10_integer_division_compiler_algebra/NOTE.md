# Algebraic Properties of Integer Division for Compilers (`arXiv:2612.09449`)

- **Cycle:** `#2950` | **Contrib:** `#24095` | **Sweep:** `#26741`
- **Opportunity ID:** `OPP-2026-12-10-26646`
- **Domain:** `Programming Languages & Symbolic Computation (cs.PL; cs.SC)`
- **Python Verifier (`-W error`):** [`verify_compiler_int_div.py`](./verify_compiler_int_div.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=669bab7fdeddb93ec63b0bb1207f2cd00d2a7904d177c99f847c795087478d09`
- **Lean 4.36.0 Module:** [`IntegerDivisionCompilerAlgebra.lean`](./IntegerDivisionCompilerAlgebra.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies division reconstruction a = d*q + r across all 4 rounding profiles {E, T, F, C} (thm:zero-quotient, thm:exact-divisibility, eq:additive-reconstruction), no-carry quotient addition uniqueness thm:addition-no-carry, and compiler peephole simplification ((8i+j) %_T 128) /_T 8 = i %_T 16.

- Verified 3 exact integer suites across all (a, d) sign pairs for E/T/F/C rounding profiles, no-carry addition, and the 64x8 compiler peephole rewrite chain
- Formalized 20 Init-only Lean 4.36.0 theorems including div_rem_reconstruction, no_carry_quotient_addition, and peephole_reconstruct_inner (ALL_ZERO_BAD)
