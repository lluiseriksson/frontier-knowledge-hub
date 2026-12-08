# Frank-Wolfe Method for Optimization Problems Under Generalized (H_0, H_1)-Smoothness (`arXiv:2612.11433`)

- **Cycle:** `#1819` | **Contrib:** `#18330` | **Sweep:** `#19826`
- **Opportunity ID:** `OPP-2026-12-08-19856`
- **Domain:** `Convex & Nonconvex Optimization (math.OC)`
- **Python Verifier (`-W error`):** [`verify_frank_wolfe_h0_h1_smoothness.py`](./verify_frank_wolfe_h0_h1_smoothness.py) — `CHECKS=50`, `OVERALL: ALL PASS`, `CERT_SHA256=29dc05ffea5e149223021ece852b87fb1f5dc6ba75dcaedc78844dba9de58ccb`
- **Lean 4.36.0 Module:** [`lean/FrankWolfeH0H1Smoothness.lean`](./lean/FrankWolfeH0H1Smoothness.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes Frank-Wolfe local trust-radius guarantees H_1 ||x^{k+1}-x^k||^2 <= gamma/2 <= 1/2 < 1, generalized quadratic upper bounds, and Levitin-Polyak linear convergence on strongly convex sets.

- Verified exact Q clipped step sizes satisfying H_1 h_k^2 ||d^k||^2 <= gamma/2 < 1, quadratic (H_0, H_1) descent inequalities, and gamma-quasar-convex termination gaps
- Formalized 20 Init-only Lean 4.36.0 theorems for (H_0, H_1) coefficient monotonicity, trust-radius halving strict bound < 1, and smoothness positivity (ALL_ZERO_BAD)
