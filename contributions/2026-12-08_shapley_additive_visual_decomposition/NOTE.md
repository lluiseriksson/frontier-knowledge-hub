# Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From? (`arXiv:2612.11495`)

- **Cycle:** `#2114` | **Contrib:** `#18780` | **Sweep:** `#20566`
- **Opportunity ID:** `OPP-2026-12-08-20596`
- **Domain:** `3DQA Attribution & Cooperative Game Theory (cs.CV, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_shapley_additive_visual_decomposition.py`](./verify_shapley_additive_visual_decomposition.py) — `CHECKS=10`, `OVERALL: ALL PASS`, `CERT_SHA256=85ea90ecafad63536a485a5d2e140d752ac88b3c17580490adc814d7a969d102`
- **Lean 4.36.0 Module:** [`lean/ShapleyAdditiveVisualDecomposition.lean`](./lean/ShapleyAdditiveVisualDecomposition.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies additive-game Shapley attribution phi_j(v) = c_j via factorial coalition weight sums and 4-branch logit decomposition.

- Verified 10 exact-Q Shapley enumerations (n=2..4) and factorial binomial weight identities up to n=7
- Formalized 20 Init-only Lean 4.36.0 theorems including margVal_const, shapleyAvg4_unit_const, and zTotal_visual_gain (ALL_ZERO_BAD)
