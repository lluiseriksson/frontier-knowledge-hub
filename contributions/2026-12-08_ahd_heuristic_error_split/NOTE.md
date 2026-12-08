# Enhancing Structural Fitness Evaluation Fidelity in LLM-driven Automated Heuristic Design via Affordable Parameter Optimization (`arXiv:2612.11134`)

- **Cycle:** `#2272` | **Contrib:** `#19208` | **Sweep:** `#21169`
- **Opportunity ID:** `OPP-2026-12-08-21199`
- **Domain:** `LLM Automated Heuristic Design & Determinantal Diversity (cs.AI, cs.SE)`
- **Python Verifier (`-W error`):** [`verify_ahd_heuristic_error_split.py`](./verify_ahd_heuristic_error_split.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2d82fdaddb08e8915787daeb621eb6a8b179636bd4582169480393c2d2acc6dc`
- **Lean 4.36.0 Module:** [`lean/AhdHeuristicErrorSplit.lean`](./lean/AhdHeuristicErrorSplit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies surrogate heuristic fitness evaluation bias delta_tilde = delta_star + eps_A - eps_B and Cholesky residual variance floor d_h <= S_hh.

- Verified 3 exact-Q heuristic hyperparameter optimization comparisons confirming non-negative optimization gap and Cholesky shrinkage
- Formalized 20 Init-only Lean 4.36.0 theorems including rankTilde_eq_star_plus_bias, cholResid_le_self, and rankTilde_trans (ALL_ZERO_BAD)
