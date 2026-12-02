# MLMC Telescoping Cauchy–Schwarz Optimality, Triadic Step Sharpening ($-29.2\%$), & Appendix A Lower-Bound Sharpenings for Distributed Norm Estimation

- **Original Paper:** David P. Woodruff (Carnegie Mellon University & Google Research), Shenghao Xie (Carnegie Mellon University), and Samson Zhou (Texas A&M University), *"Tight Bounds for Distributed Norm Estimation"*, [arXiv:2612.02270](https://arxiv.org/abs/2612.02270) (2026).
- **Author Attribution Policy:** The telescoping bias-reduction protocol for $1 < p < 2$ (`alg:static_bias_reduction`, `thm:main_static`), continuous monitoring and adversarially robust extensions (`thm:main_continuous`, `thm:robust_fp`), and Appendix A `UniqueOR_k` base-level difference-estimator lower bound (`lem:unique_or_lower_bound`, `thm:base_difference_lower_bound`) belong to David P. Woodruff, Shenghao Xie, and Samson Zhou (arXiv:2612.02270). Our contribution proves exact Cauchy–Schwarz optimality of the telescoping schedule, sharpens the telescoping step ratio ($-29.2\%$) and Appendix A constants, and formalizes the core algebraic certificates in Lean 4.36.0.

## Summary of New Results

1. **Exact Cauchy–Schwarz MLMC Optimality & Triadic Step-Ratio Sharpening ($r = 2 \to r = 3$, $-29.2\%$ Communication Constant):**
   - Proves the exact algebraic factorization $(\alpha_{\ell-1}^2 + \alpha_\ell^2)(\alpha_\ell^{-2} + \alpha_{\ell-1}^{-2}) = (r_\ell + 1/r_\ell)^2$ ($r_\ell = \alpha_{\ell-1}/\alpha_\ell$) and the universal Cauchy–Schwarz excess identity in Lean 4.
   - By strict convexity of $2\cosh t$, uniform geometric step ratios uniquely minimize total telescoping communication for fixed $L$, establishing that the $\Theta(\log^2(1/\varepsilon))$ factor is unavoidable for independent-level MLMC telescoping with $\beta = \gamma = 2$.
   - Certifies in pure $\mathbb{Q}$ and ZERO-AXIOM Lean 4 that replacing the dyadic schedule $r = 2$ with the integer **triadic** schedule $r = 3$ cuts the telescoping constant factor by **$> 29.2\%$** ($g(3)^2 / g(2)^2 < 708/1000$, and $> 10.4\%$ in the single-term $r/\ln r$ model), placing $r = 3$ within $1.3\%$ of the continuous Laplace-limit global optimum $r^* = e^{t^*} \in (3.319, 3.320)$ ($t^* \tanh t^* = 1$). Concretely, $L = 4, r = 3$ reaches finer accuracy $R = 81 > 64$ at cost $1600/9 < 225$ ($L = 6, r = 2$).

2. **Appendix A Sharpenings (`lem:unique_or_lower_bound` & `thm:base_difference_lower_bound`):**
   - **Yao Distribution Sharpening ($k/6 \to 5k/28$, $+7.14\%$):** Optimizes the mass $p$ on $0^k$ to maximize $f(p) = p(1 - \frac{1}{3(1-p)})$, proving universally in Lean 4 that $(4 - 2\sqrt{3})/3 \approx 0.17863$ is the exact supremum (attained at $p^* = 1 - 1/\sqrt{3}$), with the explicit rational choice $p = 3/7$ attaining $5k/28 > k/6$.
   - **$2.5\times$/$4\times$ Regime Sharpening of Theorem `thm:base_difference_lower_bound`:** Proves via Bernoulli's inequality that $\eta = \varepsilon/4$ (sharpening $\varepsilon/10$) and all $0 < \varepsilon \le 1$ (relaxing $\varepsilon \le 1/4$) satisfy both difference-estimator promises for every $p > 1$.

3. **Sharp Preliminary Analytic Constants (`lem:exp:min:1` & `lem:inverse_marginal`):**
   Certifies $\mathbb{E}[\min(1, c/\mathbf{e})] \le c(1 + e^{-1} + \ln(1/c)) < c(11/8 + \ln(1/c))$ (sharpening $2 \to 11/8$) and exact squared inequalities yielding the sharp constant $4/3$ for Lemma `lem:inverse_marginal` at $p = 3/2$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_distributed_norm_telescoping.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 3e129e2bd460d861`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `DistributedNormTelescoping.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `2` ZERO-AXIOM theorems).
