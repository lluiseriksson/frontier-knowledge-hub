# Proper infiniteness does not imply K_1-injectivity (`arXiv:2612.11305`)

- **Cycle:** `#1856` | **Contrib:** `#18367` | **Sweep:** `#19863`
- **Opportunity ID:** `OPP-2026-12-08-19893`
- **Domain:** `Operator Algebras & C*-K-Theory (math.OA)`
- **Python Verifier (`-W error`):** [`verify_proper_infiniteness_not_k1_injective.py`](./verify_proper_infiniteness_not_k1_injective.py) — `CHECKS=26`, `OVERALL: ALL PASS`, `CERT_SHA256=daf6cc6a8c4135c6cc8eb396d11992b3d01c73118f7b054615e48604f0f67a57`
- **Lean 4.36.0 Module:** [`lean/ProperInfinitenessNotK1Injective.lean`](./lean/ProperInfinitenessNotK1Injective.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Separates proper infiniteness from K_1-injectivity via O_inf * O_inf, T_2 * T_2, and continuous C([0,1], O_inf * O_inf) fiber obstruction sets F.

- Verified exact Q orthogonal Cuntz-isometry truncations with strictly proper range trace 2n < 2n+1, SL(2,Q) unitary lifts, and BRR 8-case obstruction truth table
- Formalized 20 Init-only Lean 4.36.0 theorems for Cuntz projection deficiency, rational unitary determinant conservation, and BRR obstruction logic (ALL_ZERO_BAD)
