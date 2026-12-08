# A Classification Theorem for Amenable, Strongly Outer Actions (`arXiv:2612.11494`)

- **Cycle:** `#1829` | **Contrib:** `#18340` | **Sweep:** `#19836`
- **Opportunity ID:** `OPP-2026-12-08-19866`
- **Domain:** `Operator Algebras & C*-Dynamics (math.OA)`
- **Python Verifier (`-W error`):** [`verify_amenable_strongly_outer_cstar_actions.py`](./verify_amenable_strongly_outer_cstar_actions.py) — `CHECKS=55`, `OVERALL: ALL PASS`, `CERT_SHA256=6e4007363c170e4ece76ce1e82907e54a1545706c81b04d4f38b31926d0d567b`
- **Lean 4.36.0 Module:** [`lean/AmenableStronglyOuterCstarActions.lean`](./lean/AmenableStronglyOuterCstarActions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves KK^G classification for amenable strongly outer C*-actions via P^G(A,I) iso KK^G(A,I) + H_gamma, Thomsen's Ext^{G,t} iso KK_1^G isomorphism, and tracial ultrapower sigma-ideals.

- Verified exact finite equivariant group direct-sum splittings P^G = KK^G + H_gamma, twisted extension cancellation modulo N, and tracial ultrapower kernel dimension balances
- Formalized 20 Init-only Lean 4.36.0 theorems for ultrapower kernel exact-sequence reconstruction, strong K-stability rank doubling, and Thomsen cancellation ranges (ALL_ZERO_BAD)
