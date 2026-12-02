# Selective Inference for GLS Pruned Interaction Trees: All-$n$ Weighted Pythagorean Split Gain, Harmonic Contrast Norm, Convex Quadratic Pruning Reduction, and Gauss–Markov CATE Optimality

## Original Author Attribution & Provenance

- **Source paper:** Tomoshige Nakamura, *"Selective inference for pruned interaction trees with known unequal variances in randomized trials"*, [arXiv:2611.01134](https://arxiv.org/abs/2611.01134) (2026).
- **Original author's core contributions (strictly credited to Tomoshige Nakamura):**
  - Selective inference framework for GLS interaction trees with a shared covariate basis and known positive diagonal covariance $\Sigma = \mathrm{diag}(\sigma_i^2)$ in randomized trials, proving that weighted orthogonality reduces additive fixed-penalty pruning survival to a single quadratic inequality supplementing the growth event and yielding exact finite-sample conditional tests and confidence intervals for the pruning-invariant weighted CATE contrast.

## Our Formally Verified Exact Algebraic & Statistical Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **All-$n$ Weighted GLS Pythagorean Split-Gain Decomposition (`gls_weighted_pythagorean_all_n`):**
   Proved by list induction over arbitrary sample size $n$ and precision weights $W = \Sigma^{-1}$ that whenever the child residual $r$ and split increment $d$ satisfy $\langle r, d\rangle_W = 0$,
   $$\|r + d\|_W^2 = \|r\|_W^2 + \|d\|_W^2$$
   identically, certifying $\mathrm{RSS}_{W,\mathrm{child}} + \Delta_Q(y) = \mathrm{RSS}_{W,\mathrm{parent}}$ with $\Delta_Q(y) = (u^T W y)^2 / \|u\|_W^2 \ge 0$.
2. **Exact Harmonic Split-Contrast Norm Identity (`gls_split_harmonic_weight_identity`):**
   Proved algebraically for every parent-to-child split with positive left/right total precisions $(W_L, W_R)$ that the $W$-orthogonalized split contrast $u = \mathbf{1}_L - \frac{W_L}{W_L + W_R}\mathbf{1}$ has exact squared precision norm
   $$\|u\|_W^2 = \frac{W_L W_R}{W_L + W_R},$$
   showing how unequal variances govern split sensitivity via the harmonic mean of arm precisions.
3. **Exact 1D Conditional Line & Convex Quadratic Pruning Reduction (`selective_pruning_quadratic_reduction`):**
   Along the conditional Gaussian line $y(z) = P_\perp y + c z$ with $c = \Sigma\eta / (\eta^T\Sigma\eta)$, proved $\eta^T y(z) = z$ identically and that fixed-penalty pruning survival $\Delta_Q(y(z)) \ge \alpha$ reduces exactly to the convex quadratic inequality
   $$A z^2 + B z + C \ge 0, \qquad A = \frac{(u^T W c)^2}{\|u\|_W^2} \ge 0,$$
   certifying that the survival set is always the complement of a single bounded interval (or $\mathbb{R}$).
4. **Gauss–Markov Inverse-Variance CATE Contrast Optimality (`gauss_markov_inverse_variance_optimal`):**
   Proved via exact Cauchy–Schwarz/SOS expansion that inverse-variance weights $a_i^* = w_i / W$ uniquely achieve minimum variance $1/W_1 + 1/W_0$ among all unbiased linear contrasts (strictly beating equal-weight OLS whenever arm variances are heterogeneous).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_gls_selective_interaction_trees_sharp.py`](src/verify_gls_selective_interaction_trees_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 379730c433893b46`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/GLSSelectiveInteractionTreesSharp.lean`](lean/GLSSelectiveInteractionTreesSharp.lean) — 4 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
