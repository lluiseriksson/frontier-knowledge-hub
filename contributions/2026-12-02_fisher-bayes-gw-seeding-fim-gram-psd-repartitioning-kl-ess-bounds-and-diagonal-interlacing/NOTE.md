# Fisher and Bayes for Gravitational-Wave Inference: Exact FIM Gram Positivity, Posterior-Repartitioning KL Identity, All-$N$ SMC ESS Bounds, and Diagonal-Truncation Interlacing

## Original Author Attribution & Provenance

- **Source paper:** Gregory Ashton & Michael J. Williams, *"Fisher and Bayes: accelerated gravitational-wave inference with model-informed seeding"*, [arXiv:2611.37229](https://arxiv.org/abs/2611.37229) (2026).
- **Original authors' core contributions (strictly credited to Ashton & Williams):**
  - Multi-mode Laplace-mixture seeding distribution $g(\theta)$ built via differential evolution, Latin-hypercube + symmetry-mirror mode searches, and prior-informed Fisher curvature (eq. 13).
  - Full vs. diagonal prior truncation (Section 2.4) and four downstream sampling architectures: in-prior sampling, rejection sampling (eq. 16), tempered SMC via `ASPIRE` (eq. 17), and posterior repartitioning for nested sampling (`dynesty+PR`, eq. 18), achieving up to $\sim 4\times$ speed-ups on gravitational-wave signals with P–P validation.

## Our Formally Verified Exact Statistical & Linear-Algebraic Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal All-Frequency Gram Positive-Semidefiniteness of the FIM (`fisher_gram_psd_universal`):**
   Proved by induction over arbitrary nonnegative inverse-PSD frequency weights $w_f \ge 0$ that $\mathbf{v}^T \mathbf{\Gamma} \mathbf{v} = \sum_f w_f (\mathbf{J}_f \cdot \mathbf{v})^2 \ge 0$, contrasted with the observed-Hessian indefiniteness barrier $\mathbf{H} = \mathbf{\Gamma} - \langle n | \partial^2 h\rangle - \partial^2 \ln\pi$.
2. **Exact Posterior-Repartitioning Invariance & Missed-Mode KL Penalty (`posterior_repartitioning_evidence_invariant`):**
   Proved exact discrete evidence preservation under $\tilde{\mathcal{L}}\tilde{\pi} = \mathcal{L}\pi$ and verified the exact nested-sampling KL-contraction difference $D_{\mathrm{KL}}(p\|\pi) - D_{\mathrm{KL}}(p\|g) = \mathbb{E}_p[\ln(g/\pi)]$, demonstrating explicitly via exact rational witnesses how a missed mode turns $\prod (g_i/\pi_i)^{n_i} < 1$ (increasing nested-sampling contraction cost above prior sampling, quantifying Section 2.5.4).
3. **Exact Rejection-Sampling Acceptance Identity (`rejection_sampling_acceptance_identity`):**
   Proved for arbitrary discrete partitions that $M \cdot P_{\mathrm{acc}} = \mathcal{Z}$ identically, certifying unbiasedness of $\hat{\mathcal{Z}} = M \hat{P}_{\mathrm{acc}}$ and exact $1/\kappa$ global efficiency collapse when a single poorly matched tail inflates $M$ by $\kappa$.
4. **All-$N$ List-Inductive Tempered-SMC ESS Bounds & Schedule Monotonicity (`smc_ess_lower_bound_all_n`, `smc_ess_upper_bound_all_n`, `smc_efficiency_schedule_strict_mono`):**
   Proved BOTH sides of the universal effective-sample-size inequality for **every** particle count $N$ and all nonnegative weights $w_i \ge 0$:
   $$\sum_{i=1}^N w_i^2 \le \left(\sum_{i=1}^N w_i\right)^2 \le N \sum_{i=1}^N w_i^2 \quad\Longleftrightarrow\quad \frac{1}{N} \le \frac{\mathrm{ESS}(w)}{N} \le 1,$$
   alongside strict monotonicity of the adaptive efficiency schedule $e(\beta) = e_0 + (e_1 - e_0)\beta^r$.
5. **Exact Diagonal-Truncation Determinant Inflation & Minor-Axis Interlacing (`diagonal_truncation_inflation_and_interlacing`):**
   Proved for any $2 \times 2$ SPD covariance with marginal variances $a = \sigma_1^2, b = \sigma_2^2$ and correlation $\rho = r/D$ ($|r| < D$) that diagonal truncation inflates determinant by exact factor $1/(1 - \rho^2) \ge 1$ and that the characteristic polynomial evaluated at $\lambda = \min(a, b)$ equals $-a b \rho^2 \le 0$ (strictly $< 0$ for $\rho \ne 0$), proving $\lambda_{\min}(\Sigma) < \min(\sigma_1^2, \sigma_2^2) < \lambda_{\max}(\Sigma)$ — quantitatively explaining why diagonal truncation rescues overly narrow correlated Fisher ellipses (Sections 2.4 & 3.2).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_fisher_bayes_gw_seeding_sharp.py`](src/verify_fisher_bayes_gw_seeding_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 766c8d9a64800da7`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/FisherBayesGWSeedingSharp.lean`](lean/FisherBayesGWSeedingSharp.lean) — 7 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
