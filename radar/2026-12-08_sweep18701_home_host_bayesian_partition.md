# Sweep #18701 — Home-Host Product Partition Prior & Exact Detailed-Balance Reversible Sampler (`arXiv:2612.09767`, Cycle #1584)

- **Date:** 2026-12-08
- **Paper:** *Local versus global borrowing of patient-specific treatment effects in series of N-of-1 trials: a Bayesian home-host clustering model*, `arXiv:2612.09767` (`Bayesian Nonparametrics, Product Partition Models & MCMC (stat.ME, math.ST)`)
- **Contribution:** [#17434 — `contributions/2026-12-08_home_host_bayesian_partition/NOTE.md`](../contributions/2026-12-08_home_host_bayesian_partition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18731` | **Lemma ID:** `LEM-2026-12-08-333316943`
- **Verification:** **CLEAN PASS** — python -W error verify_home_host_bayesian_partition.py -> CHECKS=1663/1663, OVERALL: ALL PASS; lean -DwarningAsError=true HomeHostBayesianPartition.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `5bfb5f354a38c6d05b624dbde2444dc3b68d07b2cea42ece72e84611fc187c99`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive brute-force enumeration of ALL idempotent home-host vectors up to N=6 (203 Bell partitions) confirming p(C) prop r^(N-K)*prod(n_k) and p(K) prop C(N,K)*K^(N-K)*r^(N-K)
Exact algebraic detailed-balance reciprocity verification across all reversible cluster-merge/split, singleton-merge/return-home, and switch move pairs
Exact Schur-concave discrete cluster balance inequality and Prais-Winsten AR(1) stationary marginal variance factor 1/(1 - rho^2) = 25/21 at rho = 2/5
