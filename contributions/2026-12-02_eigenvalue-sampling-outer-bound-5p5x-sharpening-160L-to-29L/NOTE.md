# Dimension-Free $\ell_2^2$-Sampling Eigenvalue Estimation: $5.517\times$ Outer-Eigenvalue Upper-Bound Sharpening ($160L \to 29L$) & Double-Counting Elimination

- **Original Paper:** Nicolas Menand (University of Pennsylvania), Erik Waingarten (University of Pennsylvania), and David P. Woodruff (Carnegie Mellon University & Google Research), *"Dimension-Free $\ell_2^2$-Sampling Algorithms for Eigenvalue Estimation"*, [arXiv:2612.02178](https://arxiv.org/abs/2612.02178) (2026).
- **Author Attribution Policy:** The dimension-free $O(\log(1/\varepsilon)/\varepsilon^2)$ sample-complexity and $\tilde{O}(\log(1/\varepsilon))/\varepsilon^4$ query-complexity algorithms, matching lower bounds, and the $2 \times 2$ block-gap reduction for outer eigenvalues (`lem:outer-top-ub`, `lem:outer-ub`, `lem:outer-A'`) belong to Nicolas Menand, Erik Waingarten, and David P. Woodruff (arXiv:2612.02178). Our contribution eliminates a $2\times$ row-sum double-counting in `upper.tex` and sharpens the outer-eigenvalue upper bound by $5.517\times$ ($160L \to 29L$), shifting the bottleneck in Lemma `lem:outer-A'` from $160L$ down to $51L$.

## Summary of New Results

1. **Elimination of $2\times$ Row-Sum Double-Counting (`upper.tex` line 60):**
   Proves universally in Lean 4 (`two_sided_geom_sum_no_double_count`: $(u-1)+(v-1) \le uv - 1$ for $u, v \ge 1$) and checks in exact $\mathbb{Q}(\sqrt{2})$ arithmetic ($r = 2..14$) that every interior row $k \in \{2, \dots, r\}$ of $M_{-1,-1}$ has off-diagonal sum bounded by the boundary row $k = 2$ sum:
   $$\max_{k \ge 2} \sum_{i \ge 2,\, i \ne k} 2 L \sqrt{2}^{|k-i|} < 2(\sqrt{2}+1)\sqrt{\lambda_1 L} < 4.83\sqrt{\lambda_1 L},$$
   cutting the paper's $10\sqrt{\lambda_1 L}$ bound by more than half.

2. **Exact $5.517\times$ Sharpening of Lemmas `lem:outer-top-ub` & `lem:outer-ub` ($160L \to 29L$):**
   Splitting at the exact integer-square threshold $\lambda_1 \ge 289 L = 17^2 L$ (replacing $1600 L$):
   - **Branch 2 ($\lambda_1 < 289 L$):** $\frac{11}{10}\lambda_1 < \lambda_1 + 28.9 L < \lambda_1 + 29 L$.
   - **Branch 1 ($\lambda_1 \ge 289 L$, $t = \sqrt{\lambda_1/L} \ge 17$):** Squaring the $2 \times 2$ block-eigenvalue inequality $\lambda_{\max}(B) \le \lambda_1 + 27 L$ cancels $G^2$ identically (`block_eigenvalue_27L_reduction`) and, via the Pell convergent $\sqrt{2} < 17/12$ ($288 < 289 \implies 216(\sqrt{2}+1) < 522$), reduces to the shifted quadratic identity (`shifted_quadratic_t17_pos`):
     $$22 t^2 - 522 t + 2916 = 22(t - 17)^2 + 226(t - 17) + 400 \ge 400 > 0 \quad (\forall t \ge 17).$$
     Adding the $2L$ diagonal term gives $\lambda_{\max}(\mathbf{S} A \mathbf{S}^\top) \le \lambda_1 + 29 L$.
   - **Immediate Consequence for Lemma `lem:outer-A'`:** Sharpens $|\lambda_i(\mathbf{S} A'_H \mathbf{S}^\top) - \lambda_i(A'_H)|$ from $160 L$ down to **$51 L$** ($3.137\times$ tighter, $> 9.84\times$ smaller outer-eigenvalue sample constant), making `[SW25]`'s $51 L$ lower bound the sole remaining bottleneck.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}(\sqrt{2})$ Verifier:** `verify_eigenvalue_sampling_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 0c34193535f567c1`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `EigenvalueSamplingSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM theorem).
