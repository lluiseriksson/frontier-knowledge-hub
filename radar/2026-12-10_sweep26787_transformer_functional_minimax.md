# Sweep #26787 — Minimax-Optimal Transformer Classification for Functional Data with a Dense-Sparse Phase Transition (`arXiv:2612.09337`, Cycle #2996)

- **Date:** 2026-12-10
- **Paper:** *Minimax-Optimal Transformer Classification for Functional Data with a Dense-Sparse Phase Transition*, `arXiv:2612.09337` (`Machine Learning & Functional Data Classification (stat.ML; cs.LG)`)
- **Contribution:** [#24141 — `contributions/2026-12-10_transformer_functional_minimax/NOTE.md`](../contributions/2026-12-10_transformer_functional_minimax/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26692` | **Verifier SHA-256:** `15bd9fcc72214348035cb1d4bf12d8a908e1c5732bd5103f5622ce26cd586b54`
- **Verification:** **CLEAN PASS** — `python -W error verify_transformer_minimax.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TransformerFunctionalMinimax.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering attention hull bounds, ReLU L2 & 1-Lipschitz contraction, and dense-vs-sparse minimax convergence comparisons
- Formalized 20 Init-only Lean 4.36.0 theorems including relu_sub_upper, relu_sq_le_sq, and attention_convex_hi (ALL_ZERO_BAD)
