# On the arithmetic of Krull monoids with small class groups (`arXiv:2612.09651`)

- **Cycle:** `#2867` | **Contrib:** `#23632` | **Sweep:** `#26213`
- **Opportunity ID:** `OPP-2026-12-10-26118`
- **Domain:** `Additive Combinatorics & Ring Theory, Krull Monoids C_4^3 (math.CO)`
- **Python Verifier (`-W error`):** [`verify_krull_c4_cube.py`](./verify_krull_c4_cube.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=94298a8ea40decf73508bab41f76afc0fab35580578909f0d9c28aa54798db63`
- **Lean 4.36.0 Module:** [`KrullMonoidsC4Cube.lean`](./KrullMonoidsC4Cube.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies D(C_4^3) = 10, cross number k(C_4^3) = 9/4, exhaustive 2^10 subset minimality of length-10 zero-sum forms (i), (ii), (iii) mod 4, and F_2^3 determinant obstructions.

- Verified 3 exact finite-group suites covering exhaustive 1024-subset zero-sum minimality of U1, U2, U3 in C_4^3 and F_2^3 projection determinants
- Formalized 20 Init-only Lean 4.36.0 theorems including rank_three_formula_3n_minus_2, davenport_c4_cube_monotone, and lifting_coordinate_sum_parity (ALL_ZERO_BAD)
