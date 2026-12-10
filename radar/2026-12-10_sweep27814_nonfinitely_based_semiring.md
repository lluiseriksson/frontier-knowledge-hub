# Sweep #27814 — A Nonfinitely Based Additively Idempotent Semiring Whose Zero Extension Is Finitely Based (`arXiv:2612.08968`, Cycle #3133)

- **Date:** 2026-12-10
- **Paper:** *A Nonfinitely Based Additively Idempotent Semiring Whose Zero Extension Is Finitely Based*, `arXiv:2612.08968` (`Group Theory / Universal Algebra (math.GR)`)
- **Contribution:** [#25023 — `contributions/2026-12-10_nonfinitely_based_semiring/NOTE.md`](../contributions/2026-12-10_nonfinitely_based_semiring/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27719` | **Verifier SHA-256:** `01d710e5cbf29531706f485299509dcd1c04fd7c8274b26cc596f71a5020edec`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonfinitely_based_semiring.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonfinitelyBasedSemiring.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exhaustive finite ai-semiring suites confirming associativity/distributivity, all 5 Var(B^0) identities on {0, e, 1}^3, and poset antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including bool_ai_long_absorb, bool_ai_quadratic_absorb, and bool_ai_order_trans (ALL_ZERO_BAD)
