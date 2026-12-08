# Sweep #18181 — Superlinear SPDE Euler Moment Divergence (`arXiv:2612.08506`, Cycle #1509)

- **Date:** 2026-12-08
- **Paper:** *Moment Divergence of Fully Discrete Euler Approximations for Superlinear SPDEs*, `arXiv:2612.08506` (`Stochastic PDE Numerics / Moment Blow-up (math.NA, math.PR)`)
- **Contribution:** [#17009 — `contributions/2026-12-08_superlinear_spde_euler_divergence/NOTE.md`](../contributions/2026-12-08_superlinear_spde_euler_divergence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18211` | **Lemma ID:** `LEM-2026-12-08-333316868`
- **Verification:** **CLEAN PASS** — python -W error verify_superlinear_spde_euler_divergence.py -> CHECKS=32/32, OVERALL: ALL PASS; lean -DwarningAsError=true SuperlinearSpdeEulerDivergence.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `4d2d928454e34e6a697c4de697ee1dabfae8156cb175145a5e8aafc0ce9c791d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact supremum bounds C_{beta_hat} = sup_{x>0} x^{1-beta_hat}(1+x)^{-2} (1/4 at beta=0, 27/256 squared at beta=1/2)
Spectral resolvent contraction s_{N,tau} = (1+tau*lam_N)^{-1} in (0,1) and Markov rare-event bound p_K in (0,1)
Doubly-exponential lower tower 2^{p q^{M-1}} dominating M^{2*gamma_q} regardless of Q-Wiener covariance smoothness
