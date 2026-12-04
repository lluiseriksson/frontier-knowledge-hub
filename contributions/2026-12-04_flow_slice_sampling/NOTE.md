# Cycle #399 — arXiv:2612.06030: Flow-based Slice Sampling

- **Paper:** *Flow-based Slice Sampling* (Anne Gierich, Paul Hagemann, Björn Sprungk, `arXiv:2612.06030`, `math.PR` / `stat.ML`)
- **Total Verified Theorems:** `6,940` (`6,920 -> 6,940`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_flow_slice_sampling.py` (`python -W error`, zero-float `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_flow_slice_sampling.json` (`CERT_SHA256=c290f1709172e15c87a85496c7a93bec51ea4f5391a962da91d4dd478de5d301`)
  - Lean 4.36.0 Proof: `FlowSliceSampling.lean` (20 theorems in `namespace FlowSliceSampling`)

## Summary of Formal & Computational Verification

1. **Joint Slice Conditioning & SNIS Estimator (`Prop. prop:joint_slice`, `Alg. alg:snis_training`):**
   - Verified on an exact rational 5-state Bayesian prior/likelihood system (`Z = 37/10`) that slab-integrated joint measure $\Pi(dx\,du) = Z^{-1}\mathbf{1}_{(0, L(x))}(u)\pi_0(dx)\,du$ recovers exact posterior marginal $\pi(x_i) = \pi_0(x_i)L(x_i)/Z$ (`["1/37", "6/37", "20/37", "8/37", "2/37"]`) and normalized superlevel slice laws $\mu_u(A) = \pi_0(A\cap S_u)/\pi_0(S_u)$.
2. **Exact Detailed Balance of ISS & Adjusted FB-SS (`Sec. 4`, `Eq. eq:afbss_acceptance`):**
   - Verified exact row-stochasticity and exact detailed balance $\pi(x)P_{\mathrm{AFB}}(x,y) = \pi(y)P_{\mathrm{AFB}}(y,x)$ under **deliberately skewed** flow-matching slice proposals $q_u \neq \mu_u$, confirming target invariance independent of neural flow approximation error, and confirmed the exact stationary eigenvector solver reproduces $\pi$.
3. **Wasserstein Bias Perturbation Bound & SNIS vs `ess sup` Audit (`Lem. lem:kernel_error`, `Thm. thm:bias`):**
   - Computed exact rational 1D Wasserstein ergodicity coefficient $\tau(P_{\mathrm{ISS}}) = 5/18 < 1$, `kernel_w1_sup = 1/10 <= ess_sup_slice_w1 = 1/10`, exact steady-state bias `W_1(post, post_fb) = 11/160 <= (1 - tau)^-1 * ess_sup = 9/65`, and verified mathematically that `Alg. 2` SNIS $u$-averaged error `snis_avg_w1 = 11/160 < 1/10` downweights rare upper superlevels relative to the worst-case `ess sup_u` hypothesis in `Lem. lem:kernel_error`.
4. **Continuity ODE Jacobian Reciprocity (`Eq. eq:log_density`):**
   - Verified inverse Jacobian log-density (`8/27` at `r = 3/2, d = 3`) $-\int_0^1 \nabla\cdot\hat v\,dt = -d\cdot a$ and pairwise forward/backward IMH acceptance reciprocity.
