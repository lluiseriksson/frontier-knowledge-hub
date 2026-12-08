# Sweep #19887 — Optimal bounds for the complex Paulsen problem (`arXiv:2612.11269`, Cycle #1880)

- **Date:** 2026-12-08
- **Paper:** *Optimal bounds for the complex Paulsen problem*, `arXiv:2612.11269` (`Frame Theory & Functional Analysis (math.FA)`)
- **Contribution:** [#18391 — `contributions/2026-12-08_complex_paulsen_optimal_bounds/NOTE.md`](../contributions/2026-12-08_complex_paulsen_optimal_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19917` | **Verifier SHA-256:** `7439d0933a158e3a023359070c47f1ed5b04c695a35c50534be9c5325779e048`
- **Verification:** **CLEAN PASS** — `python -W error verify_complex_paulsen_optimal_bounds.py` -> `CHECKS=81`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ComplexPaulsenOptimalBounds.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q factor-18 Paulsen sandwiches, coprime quadratic asymptotics d(1-sqrt(1-eps))^2 / (d eps^2/4) -> 1, and redundant algebraic gap identities
- Formalized 20 Init-only Lean 4.36.0 theorems for factor-18 linear sandwiches, cubic redundant gap non-negativity, and coprime asymptotic ceilings (ALL_ZERO_BAD)
