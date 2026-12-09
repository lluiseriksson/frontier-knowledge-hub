# Unfolding complex time onto a Riemann surface to infer the fate of nonlinear dynamics (`arXiv:2612.10630`)

- **Cycle:** `#2512` | **Contrib:** `#21017` | **Sweep:** `#23188`
- **Opportunity ID:** `OPP-2026-12-09-22714`
- **Domain:** `Nonlinear Dynamical Systems, Riemann Time Compactification & Pade Approximants (eess.SY)`
- **Python Verifier (`-W error`):** [`verify_riemann_time_pade_dynamical.py`](./verify_riemann_time_pade_dynamical.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0d224d6847ba893b16646f109e92e80de6f24a8b849de17fbcee9dd72c0f12d8`
- **Lean 4.36.0 Module:** [`lean/RiemannTimePadeDynamical.lean`](./lean/RiemannTimePadeDynamical.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies monotone complex-time compactification tau(t) = 1 - (a/(t+a))^p, quadratic Lyapunov indicator decay, and diagonal [1/1] Pade residual tau^3.

- Verified 3 exact-Q time-compactification bijection, negative Lyapunov escape indicator monotonicity, and diagonal Pade rational residual checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pade_geom_residual_id, time_ratio_sq_le_one, and quad_indicator_even_dx (ALL_ZERO_BAD)
