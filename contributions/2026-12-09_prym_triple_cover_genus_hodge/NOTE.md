# Cyclic Triple Covers of Elliptic Curves and a Hermitian Modular Fourfold I: The Prym Map (`arXiv:2612.10122`)

- **Cycle:** `#2686` | **Contrib:** `#21921` | **Sweep:** `#24252`
- **Opportunity ID:** `OPP-2026-12-09-24157`
- **Domain:** `Algebraic Geometry & Number Theory, Prym Maps & Triple Covers (math.AG, math.NT)`
- **Python Verifier (`-W error`):** [`verify_prym_triple_cover_genus_hodge.py`](./verify_prym_triple_cover_genus_hodge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7a295c5e18bf4b887fd1bc72b724384cd761f3810709290606e28da19ada03c6`
- **Lean 4.36.0 Module:** [`lean/PrymTripleCoverGenusHodge.lean`](./lean/PrymTripleCoverGenusHodge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies triple-cover genus g(C) = n1 + n2 + 1, Hodge eigenspace dims (d, 2d - n2) with d = (n1 + 2*n2)/3, and family dim tables.

- Verified 3 exact-integer Hodge eigenspace and genus decomposition rows ((1,1)->g=3, (1,2)->g=4, (2,2)->g=5)
- Formalized 20 Init-only Lean 4.36.0 theorems including hodge_dimension_identity_scaled, prym_dimension_formula, and hodge_difference_invariant (ALL_ZERO_BAD)
