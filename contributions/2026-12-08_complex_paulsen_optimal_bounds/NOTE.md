# Optimal bounds for the complex Paulsen problem (`arXiv:2612.11269`)

- **Cycle:** `#1880` | **Contrib:** `#18391` | **Sweep:** `#19887`
- **Opportunity ID:** `OPP-2026-12-08-19917`
- **Domain:** `Frame Theory & Functional Analysis (math.FA)`
- **Python Verifier (`-W error`):** [`verify_complex_paulsen_optimal_bounds.py`](./verify_complex_paulsen_optimal_bounds.py) — `CHECKS=81`, `OVERALL: ALL PASS`, `CERT_SHA256=7439d0933a158e3a023359070c47f1ed5b04c695a35c50534be9c5325779e048`
- **Lean 4.36.0 Module:** [`lean/ComplexPaulsenOptimalBounds.lean`](./lean/ComplexPaulsenOptimalBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves tight linear Paulsen distance bounds (eps*d)/6 <= p_{d,n}(eps) <= 3*eps*d when gcd(d,n) > 1, orbit normal-space cross-sections N_A, and redundant bounds.

- Verified exact Q factor-18 Paulsen sandwiches, coprime quadratic asymptotics d(1-sqrt(1-eps))^2 / (d eps^2/4) -> 1, and redundant algebraic gap identities
- Formalized 20 Init-only Lean 4.36.0 theorems for factor-18 linear sandwiches, cubic redundant gap non-negativity, and coprime asymptotic ceilings (ALL_ZERO_BAD)
