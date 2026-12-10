# Minimax-Optimal Transformer Classification for Functional Data with a Dense-Sparse Phase Transition (`arXiv:2612.09337`)

- **Cycle:** `#2996` | **Contrib:** `#24141` | **Sweep:** `#26787`
- **Opportunity ID:** `OPP-2026-12-10-26692`
- **Domain:** `Machine Learning & Functional Data Classification (stat.ML; cs.LG)`
- **Python Verifier (`-W error`):** [`verify_transformer_minimax.py`](./verify_transformer_minimax.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=15bd9fcc72214348035cb1d4bf12d8a908e1c5732bd5103f5622ce26cd586b54`
- **Lean 4.36.0 Module:** [`TransformerFunctionalMinimax.lean`](./TransformerFunctionalMinimax.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies transformer attention convex aggregation bounds eq:transformer, ReLU non-expansiveness and norm contraction ||sigma(x)|| <= ||x|| eq:f, and minimax dense-vs-sparse rate ordering.

- Verified 3 exact-Q suites covering attention hull bounds, ReLU L2 & 1-Lipschitz contraction, and dense-vs-sparse minimax convergence comparisons
- Formalized 20 Init-only Lean 4.36.0 theorems including relu_sub_upper, relu_sq_le_sq, and attention_convex_hi (ALL_ZERO_BAD)
