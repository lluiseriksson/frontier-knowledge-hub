# Sweep #18168 — Contractive Unbiased MCMC Bounds (`arXiv:2612.07272`, Cycle #1496)

- **Date:** 2026-12-08
- **Paper:** *Efficiency bounds for the coalescing, lagged, unbiased Markov chain Monte Carlo estimator under contractivity*, `arXiv:2612.07272` (`Markov Chain Monte Carlo / Optimal Transport Coupling (math.ST, math.PR)`)
- **Contribution:** [#16996 — `contributions/2026-12-08_unbiased_mcmc_contractive_bounds/NOTE.md`](../contributions/2026-12-08_unbiased_mcmc_contractive_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18198` | **Lemma ID:** `LEM-2026-12-08-333316855`
- **Verification:** **CLEAN PASS** — python -W error verify_unbiased_mcmc_contractive.py -> CHECKS=1494/1494, OVERALL: ALL PASS; lean -DwarningAsError=true UnbiasedMcmcContractiveBounds.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c3536e8b24cec670050f8b5f642fdf28db5c295d42ed617980cba29b267f8d86`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Non-asymptotic residue-cycle geometric sum bound (floor(T/L)+1)/(kappa1*T) <= (1/L + 1/T)/kappa1 vanishing at exact delta=0 coalescence
Order-2 transport variance contraction prefactor collapse (1+r1^L)/(1-r1^L) * 1/(1-r2^(2L)) <= 1/(1-r2^L)^2 via Jensen k1 >= k2
Sharp second-moment bias-correction exponential burn-in bound O((1-k2)^{2B} / (T^2 k2^2)) matched across exact Q grid
