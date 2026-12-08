# Sweep #18160 — Log-Moment Closure, Truncated Wasserstein Metric Inequality & Hopf FTLE Sign Dichotomy (`arXiv:2612.07717`, Cycle #1488)

- **Date:** 2026-12-08
- **Paper:** *Convergence of the laws of finite-time Lyapunov exponents for stochastic partial differential equations in truncated Wasserstein distances*, `arXiv:2612.07717` (`math.PR`)
- **Contribution:** [#16988 — `contributions/2026-12-08_spde_ftle_truncated_wasserstein/NOTE.md`](../contributions/2026-12-08_spde_ftle_truncated_wasserstein/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18190` | **Lemma ID:** `LEM-2026-12-08-333316847`
- **Verification:** **CLEAN PASS** — exact Q O_log(1) submultiplicativity, Pade concave bridge & Hopf FTLE threshold verifier (SHA-256 `f6fdd3eacfe784b1d847ff3a388f33e59b76b7462f9a0f8a55897b5729324b63`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Inequalities 1+xy <= (1+x)(1+y) and 1+(x+y) <= (1+x)(1+y) close O_log(1) random variables under sums and products despite unsigned quadratic terms.
- Concave logarithmic envelope min(x,1) <= ln(1+x/delta)/ln(1+1/delta) upgrades Wasserstein invariant-measure bounds into C_T/log(1/eps) truncated FTLE convergence.
- Multiscale nu = sigma = eps^2 Swift-Hohenberg reduction detects Hopf transitions via lambda_T^U <= nu < 0 vs liminf P(lambda_T^U > 0) >= P(lambda_T^a > 0) > 0.
