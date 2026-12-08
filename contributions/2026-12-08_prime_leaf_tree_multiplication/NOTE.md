# Prime-Leaf Tree Theory - Arithmetic as the statistical mechanics of multiplication histories (`arXiv:2612.10941`)

- **Cycle:** `#1943` | **Contrib:** `#18454` | **Sweep:** `#19950`
- **Opportunity ID:** `OPP-2026-12-08-19980`
- **Domain:** `Multiplicative Combinatorics & Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_prime_leaf_tree_multiplication.py`](./verify_prime_leaf_tree_multiplication.py) — `CHECKS=278`, `OVERALL: ALL PASS`, `CERT_SHA256=502935bd1d7016a46bc3df91aef8f765d11c87544dab91094f65d4e87b144278`
- **Lean 4.36.0 Module:** [`lean/PrimeLeafTreeMultiplication.lean`](./lean/PrimeLeafTreeMultiplication.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Enumerates planar and non-planar prime factorization histories via Catalan generating series Z_T = P + Z_T^2, OEIS A008480 ordered words, and Wedderburn-Etherington trees.

- Verified 278 exact-Z Catalan Segner recurrences, A008480 ordered prime-word counts, Wedderburn-Etherington 1,1,1,2,3,6,11,23 trees, and series Z_T = P + Z_T^2
- Formalized 20 Init-only Lean 4.36.0 theorems certifying Segner and Wedderburn-Etherington exact recursions and tree lower bounds (ALL_ZERO_BAD)
