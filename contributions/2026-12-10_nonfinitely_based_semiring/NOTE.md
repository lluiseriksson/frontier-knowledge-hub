# A Nonfinitely Based Additively Idempotent Semiring Whose Zero Extension Is Finitely Based (`arXiv:2612.08968`)

- **Cycle:** `#3133` | **Contrib:** `#25023` | **Sweep:** `#27814`
- **Opportunity ID:** `OPP-2026-12-10-27719`
- **Domain:** `Group Theory / Universal Algebra (math.GR)`
- **Python Verifier (`-W error`):** [`verify_nonfinitely_based_semiring.py`](./verify_nonfinitely_based_semiring.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=01d710e5cbf29531706f485299509dcd1c04fd7c8274b26cc596f71a5020edec`
- **Lean 4.36.0 Module:** [`NonfinitelyBasedSemiring.lean`](./NonfinitelyBasedSemiring.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies finite Var(B^0) basis identities eq:comm..eq:quadratic, additive idempotency x + x = x, and natural partial order x <= y <=> x + y = y antisymmetry & transitivity.

- Verified 3 exhaustive finite ai-semiring suites confirming associativity/distributivity, all 5 Var(B^0) identities on {0, e, 1}^3, and poset antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including bool_ai_long_absorb, bool_ai_quadratic_absorb, and bool_ai_order_trans (ALL_ZERO_BAD)
