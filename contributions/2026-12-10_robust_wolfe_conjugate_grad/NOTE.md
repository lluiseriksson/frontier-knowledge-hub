# Wolfe-Type Non-linear Conjugate Gradient Methods for Robust Multiobjective Optimization (`arXiv:2612.08675`)

- **Cycle:** `#3241` | **Contrib:** `#25496` | **Sweep:** `#28367`
- **Opportunity ID:** `OPP-2026-12-10-28272`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_robust_wolfe_conjugate_grad.py`](./verify_robust_wolfe_conjugate_grad.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=31cb7cdc4691ef1cd36ae3066821800befcc1ceee4869216047b070077bcdb15`
- **Lean 4.36.0 Module:** [`RobustWolfeConjugateGrad.lean`](./RobustWolfeConjugateGrad.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gerstewitz scalarization subadditivity and Lipschitz L_inf difference bound (lem:phi-properties), self-dual orthant cone K^* = K = R^m_+ pairing nonnegativity (eq:cone), and finite-uncertainty robust counterpart F_1(x) = max_i (x - xi_i)^2 midpoint convexity 4 <= 13/2 (eq:robust-counterpart-intro).

- Verified 3 exact-Q robust optimization suites confirming Gerstewitz scalarization bounds, orthant dual-cone pairing 7/3 >= 0, and finite-scenario minimax midpoint convexity
- Formalized 20 Init-only Lean 4.36.0 theorems including cone_ordering_transitive, dual_cone_pairing_nonneg, and wolfe_sufficient_descent (ALL_ZERO_BAD)
