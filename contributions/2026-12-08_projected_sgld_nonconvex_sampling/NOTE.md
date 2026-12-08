# Projected Stochastic Gradient Langevin Dynamics for Constrained Sampling on Non-convex Domains (`arXiv:2612.11298`)

- **Cycle:** `#1876` | **Contrib:** `#18387` | **Sweep:** `#19883`
- **Opportunity ID:** `OPP-2026-12-08-19913`
- **Domain:** `Stochastic Sampling & Langevin MCMC (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_projected_sgld_nonconvex_sampling.py`](./verify_projected_sgld_nonconvex_sampling.py) — `CHECKS=115`, `OVERALL: ALL PASS`, `CERT_SHA256=f4d0a623329557c9314c4480b8e25c9956f53f62910bbf6d6a43738654fce8ed`
- **Lean 4.36.0 Module:** [`lean/ProjectedSgldNonconvexSampling.lean`](./lean/ProjectedSgldNonconvexSampling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves Neumann W_2 contraction, perturbed discrete contraction W_2(mu Q^m, pi) <= (1/2) W_2(mu, pi) + Delta, and Doeblin geometric TV mixing (1 - alpha_eta)^N.

- Verified exact Q closed-form 1/2-contraction convergence to the 2*Delta stationary ball, epoch count m=ceil(tau/eta) brackets, and Doeblin geometric decays
- Formalized 20 Init-only Lean 4.36.0 theorems for invariant 2*Delta fixed-point radius bounds, strict contraction drops, and Doeblin TV decrements (ALL_ZERO_BAD)
