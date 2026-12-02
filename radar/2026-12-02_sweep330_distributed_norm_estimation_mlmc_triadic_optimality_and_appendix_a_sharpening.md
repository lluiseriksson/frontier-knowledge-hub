# Sweep #330 — Tight Bounds for Distributed Norm Estimation: MLMC Cauchy-Schwarz Optimality, Triadic Step Sharpening (-29.2% vs Dyadic) & Appendix A UniqueOR/Regime Sharpenings (`arXiv:2612.02270`)

- **Date (UTC):** 2026-12-02T14:08:38Z
- **Original author(s):** David P. Woodruff, Shenghao Xie & Samson Zhou ([arXiv:2612.02270](https://arxiv.org/abs/2612.02270))
- **Contribution:** `contributions/2026-12-02_distributed-norm-estimation-mlmc-triadic-optimality-and-appendix-a-sharpening` (#311)
- **Verification:** Python `0/0/0` (`3e129e2bd460d861`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **MLMC Cauchy–Schwarz Optimality & Triadic Step-Ratio Sharpening (`r=2 -> r=3`, `-29.2%` Constant Cut):** proves $(\alpha_{\ell-1}^2 + \alpha_\ell^2)(\alpha_\ell^{-2} + \alpha_{\ell-1}^{-2}) = (r_\ell + 1/r_\ell)^2$ and universal Cauchy–Schwarz square-excess identity in Lean 4; proves $\Theta(\log^2(1/\varepsilon))$ is exact for independent-level MLMC telescoping; certifies in pure $\mathbb{Q}$ & ZERO-AXIOM Lean 4 that integer triadic $r=3$ cuts communication by **$> 29.2\%$** vs dyadic $r=2$ (`g(3)^2/g(2)^2 < 708/1000`, within `1.3%` of the Laplace-limit global optimum $r^* = e^{t^*} \in (3.319, 3.320)$ where $t^* \tanh t^* = 1$), with concrete $L=4, r=3$ (`R=81`, cost `1600/9`) beating $L=6, r=2$ (`R=64`, cost `225`).
  - **Appendix A Sharpenings (`lem:unique_or_lower_bound` & `thm:base_difference_lower_bound`):** optimizes Yao's `UniqueOR_k` distribution to prove exact global supremum $(4-2\sqrt{3})/3$ (universal Lean 4 identity) and explicit rational `5k/28 > k/6` (`+7.14%` at $p=3/7$); sharpens Theorem A.2 from $\eta=\varepsilon/10, \varepsilon\le 1/4$ to $\eta=\varepsilon/4, \varepsilon\le 1$ ($2.5\times/4\times$) via Bernoulli's inequality.
  - **Sharp Preliminary Constants (`lem:exp:min:1` & `lem:inverse_marginal`):** certifies $1+e^{-1} < 11/8 < 2$ and universal $p=3/2$ squared inequalities for exact constant `4/3`.
