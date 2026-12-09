# Sweep #23153 — Robust MPC Design for Uncertain Systems: A Game Theory Approach (`arXiv:2612.10691`, Cycle #2477)

- **Date:** 2026-12-09
- **Paper:** *Robust MPC Design for Uncertain Systems: A Game Theory Approach*, `arXiv:2612.10691` (`Game-Theoretic Min-Max Robust MPC & Augmented Schur Margins (eess.SY)`)
- **Contribution:** [#20982 — `contributions/2026-12-09_robust_mpc_minmax_game/NOTE.md`](../contributions/2026-12-09_robust_mpc_minmax_game/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22679` | **Verifier SHA-256:** `3cc439f8fa7cd09906860deffb7387d24ec9b4c05fdfb9cbb22ce23ca5e47a79`
- **Verification:** **CLEAN PASS** — `python -W error verify_robust_mpc_minmax_game.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RobustMpcMinmaxGame.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q min-max quadratic MPC saddle cost, Schur regularization margin 1/mu - M^2/lambda > 0, and polytope feasibility checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mpc_cost_monotone, schur_margin_pos, and schur_antitone_mu (ALL_ZERO_BAD)
