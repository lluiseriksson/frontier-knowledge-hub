# Sweep #19883 — Projected Stochastic Gradient Langevin Dynamics for Constrained Sampling on Non-convex Domains (`arXiv:2612.11298`, Cycle #1876)

- **Date:** 2026-12-08
- **Paper:** *Projected Stochastic Gradient Langevin Dynamics for Constrained Sampling on Non-convex Domains*, `arXiv:2612.11298` (`Stochastic Sampling & Langevin MCMC (stat.ML)`)
- **Contribution:** [#18387 — `contributions/2026-12-08_projected_sgld_nonconvex_sampling/NOTE.md`](../contributions/2026-12-08_projected_sgld_nonconvex_sampling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19913` | **Verifier SHA-256:** `f4d0a623329557c9314c4480b8e25c9956f53f62910bbf6d6a43738654fce8ed`
- **Verification:** **CLEAN PASS** — `python -W error verify_projected_sgld_nonconvex_sampling.py` -> `CHECKS=115`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProjectedSgldNonconvexSampling.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q closed-form 1/2-contraction convergence to the 2*Delta stationary ball, epoch count m=ceil(tau/eta) brackets, and Doeblin geometric decays
- Formalized 20 Init-only Lean 4.36.0 theorems for invariant 2*Delta fixed-point radius bounds, strict contraction drops, and Doeblin TV decrements (ALL_ZERO_BAD)
