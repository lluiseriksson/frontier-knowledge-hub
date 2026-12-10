# Tight Complexity of Randomly Permuted Coordinate Descent (`arXiv:2612.09654`)

- **Cycle:** `#2866` | **Contrib:** `#23631` | **Sweep:** `#26212`
- **Opportunity ID:** `OPP-2026-12-10-26117`
- **Domain:** `Continuous Optimization, Randomly Permuted Coordinate Descent (math.OC)`
- **Python Verifier (`-W error`):** [`verify_rpcd_tight_complexity.py`](./verify_rpcd_tight_complexity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a2144c6eaf1acf0b785ac587565916669ca2f93d00880fa42bd45600f38970cc`
- **Lean 4.36.0 Module:** [`RPCDTightComplexity.lean`](./RPCDTightComplexity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies rational 3x3 Pythagorean Q_mu matrix with spectrum {mu, 1, 2-mu}, exact S_3 averaged Gauss-Seidel epoch contraction <= 1 - min(mu, 1/2), and coordinate decrease 1/2*(grad_i f)^2.

- Verified 3 exact-Q suites covering 3x3 Q_mu unit-diagonal realization, exact S_3 epoch operator E[T^T Q T], and minimax rate rho_bar(1/2) = 1/2
- Formalized 20 Init-only Lean 4.36.0 theorems including spectrum_det_factor_identity, rho_bar_small_mu_bound, and coordinate_drop_nonneg (ALL_ZERO_BAD)
