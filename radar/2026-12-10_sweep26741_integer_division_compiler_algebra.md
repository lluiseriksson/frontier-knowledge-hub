# Sweep #26741 — Algebraic Properties of Integer Division for Compilers (`arXiv:2612.09449`, Cycle #2950)

- **Date:** 2026-12-10
- **Paper:** *Algebraic Properties of Integer Division for Compilers*, `arXiv:2612.09449` (`Programming Languages & Symbolic Computation (cs.PL; cs.SC)`)
- **Contribution:** [#24095 — `contributions/2026-12-10_integer_division_compiler_algebra/NOTE.md`](../contributions/2026-12-10_integer_division_compiler_algebra/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26646` | **Verifier SHA-256:** `669bab7fdeddb93ec63b0bb1207f2cd00d2a7904d177c99f847c795087478d09`
- **Verification:** **CLEAN PASS** — `python -W error verify_compiler_int_div.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IntegerDivisionCompilerAlgebra.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact integer suites across all (a, d) sign pairs for E/T/F/C rounding profiles, no-carry addition, and the 64x8 compiler peephole rewrite chain
- Formalized 20 Init-only Lean 4.36.0 theorems including div_rem_reconstruction, no_carry_quotient_addition, and peephole_reconstruct_inner (ALL_ZERO_BAD)
