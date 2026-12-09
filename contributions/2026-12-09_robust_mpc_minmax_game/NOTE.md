# Robust MPC Design for Uncertain Systems: A Game Theory Approach (`arXiv:2612.10691`)

- **Cycle:** `#2477` | **Contrib:** `#20982` | **Sweep:** `#23153`
- **Opportunity ID:** `OPP-2026-12-09-22679`
- **Domain:** `Game-Theoretic Min-Max Robust MPC & Augmented Schur Margins (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_robust_mpc_minmax_game.py`](./verify_robust_mpc_minmax_game.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3cc439f8fa7cd09906860deffb7387d24ec9b4c05fdfb9cbb22ce23ca5e47a79`
- **Lean 4.36.0 Module:** [`lean/RobustMpcMinmaxGame.lean`](./lean/RobustMpcMinmaxGame.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies min-max quadratic MPC cost positivity, augmented Schur condition lambda > mu * M^2, and weak-duality saddle enclosure.

- Verified 3 exact-Q min-max quadratic MPC saddle cost, Schur regularization margin 1/mu - M^2/lambda > 0, and polytope feasibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mpc_cost_monotone, schur_margin_pos, and schur_antitone_mu (ALL_ZERO_BAD)
