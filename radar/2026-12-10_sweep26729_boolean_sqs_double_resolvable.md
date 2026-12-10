# Sweep #26729 — A coding-theoretic proof of the double resolvability of Boolean Steiner quadruple systems (`arXiv:2612.09476`, Cycle #2938)

- **Date:** 2026-12-10
- **Paper:** *A coding-theoretic proof of the double resolvability of Boolean Steiner quadruple systems*, `arXiv:2612.09476` (`Coding Theory & Combinatorial Designs (cs.IT; math.CO)`)
- **Contribution:** [#24083 — `contributions/2026-12-10_boolean_sqs_double_resolvable/NOTE.md`](../contributions/2026-12-10_boolean_sqs_double_resolvable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26634` | **Verifier SHA-256:** `05cb27baaf67991fc4c41ca51cea4399e9f12b339c9d62adfba1c37d3067e850`
- **Verification:** **CLEAN PASS** — `python -W error verify_boolean_sqs_codes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BooleanSQSDoubleResolvable.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact GF(2^m) suites over GF(8) and GF(32) covering all 6-element orbits, 14-block B(GF(8)) double partitions, and S_3/S_5 moments
- Formalized 20 Init-only Lean 4.36.0 theorems including boolean_quad_solve_fourth, odd_pow2_mod6_step, and coset_shift_involution_bool (ALL_ZERO_BAD)
