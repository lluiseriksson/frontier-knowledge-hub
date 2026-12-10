# A coding-theoretic proof of the double resolvability of Boolean Steiner quadruple systems (`arXiv:2612.09476`)

- **Cycle:** `#2938` | **Contrib:** `#24083` | **Sweep:** `#26729`
- **Opportunity ID:** `OPP-2026-12-10-26634`
- **Domain:** `Coding Theory & Combinatorial Designs (cs.IT; math.CO)`
- **Python Verifier (`-W error`):** [`verify_boolean_sqs_codes.py`](./verify_boolean_sqs_codes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05cb27baaf67991fc4c41ca51cea4399e9f12b339c9d62adfba1c37d3067e850`
- **Lean 4.36.0 Module:** [`BooleanSQSDoubleResolvable.lean`](./BooleanSQSDoubleResolvable.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies S_3 anharmonic orbits [t] and elliptic J-invariant bijection |Lambda| = (q-2)/6 lem:J over GF(8) and GF(32), explicit double resolution of B(GF(8)) into 7 parallel classes thm:geometry, and coset code moments S_5^3 = J(v/u) S_3^5 lem:moments.

- Verified 3 exact GF(2^m) suites over GF(8) and GF(32) covering all 6-element orbits, 14-block B(GF(8)) double partitions, and S_3/S_5 moments
- Formalized 20 Init-only Lean 4.36.0 theorems including boolean_quad_solve_fourth, odd_pow2_mod6_step, and coset_shift_involution_bool (ALL_ZERO_BAD)
