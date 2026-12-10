# Geometric and Dynamical Foundations of Nesterov's Acceleration in Optimization (`arXiv:2612.09121`)

- **Cycle:** `#3068` | **Contrib:** `#24583` | **Sweep:** `#27304`
- **Opportunity ID:** `OPP-2026-12-10-27209`
- **Domain:** `Systems and Control (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_nesterov_dynamical.py`](./verify_nesterov_dynamical.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed4f6f4ccbd28698017bfe3cd3afd944dde7e35e6e3a6df495d493fcd1e96914`
- **Lean 4.36.0 Module:** [`NesterovDynamical.lean`](./NesterovDynamical.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Lyapunov energy certificate quadratic positivity ||u||^2 - 2*a*<u,e> + mu*||e||^2 >= 0 thm:cert, NAG momentum descent eq:nag, and Newton ODE resonance discriminant 4*(a^2 - lam) prop:res.

- Verified 3 exact-Q Lyapunov and discrete NAG suites confirming completed-square positivity for a^2 <= mu, NAG descent convergence, and resonance modulus |root|^2 = lam
- Formalized 20 Init-only Lean 4.36.0 theorems including lyapunov_cert_completed_square, lyapunov_cert_nonneg, and resonance_discriminant_identity (ALL_ZERO_BAD)
