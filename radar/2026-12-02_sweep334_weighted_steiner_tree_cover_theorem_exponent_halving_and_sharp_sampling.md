# Sweep #334 — Weighted Steiner Tree Cover Theorem: Exponent Halving (14.77/17 -> 7.56, -48.8%/-55.5%), Sharp Vertex-Sampling (3->2) & Natural-Log Branching (`arXiv:2612.02338`)

- **Date (UTC):** 2026-12-02T14:41:24Z
- **Original author(s):** MohammadTaghi Hajiaghayi & Danny Mittal ([arXiv:2612.02338](https://arxiv.org/abs/2612.02338))
- **Contribution:** `contributions/2026-12-02_weighted-steiner-tree-cover-theorem-exponent-halving-and-sharp-sampling` (#315)
- **Verification:** Python `0/0/0` (`df0d5a594f9a2bba`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Sharp Vertex-Sampling Lemma (`lem:sample`: `3 -> 2` + Continuous Pareto Family):** since $|\mathrm{MSF}(R)| \le |R| - 1$ for nonempty $R$, $\mathbb{E}|E(J_R[S])| < |S|/p$ strictly, yielding $|R| \le 2p|S|$ and $|E(J_R[S])| \le 2|S|/p$ (`-33.3%` in both constants) and Pareto family $(1/\alpha, 1/(1-\alpha))$.
  - **Sharp Natural-Log Branching Potential (`sp:ineq`: `4/ln 2 -> 2`, `4/eta -> 2/eta`):** proves $\frac{1}{1+\eta} + \frac{\eta}{2} + \Sigma < 1$ for $\eta = 2t\ln(ed/t)/d \le 1/2$, $d \ge 4t$, $t \ge 5$ (Lean 4 `branching_slack_half_regime`), cutting $\eta$ by $2/\ln 2 > 2.885\times$ and halving $\mu$.
  - **Exact 3-Term AM–GM Cover Theorem Optimization (`14.77/17 -> 7.56`):** proves universal cubic AM–GM sum-of-squares identity in Lean 4 (`amgm_3term_cube_bound`); setting $\beta = \gamma = 5/4$ ($L \ge 20$) cuts the host-count exponent from `14.771` (`17` in Sec 3.3) to **`189/25 = 7.560`** (`-48.8% / -55.5%`, within `0.01%` of $6\cdot 2^{1/3}$) while cutting host edges from $nL^3+3nL$ to $nL^3 + \frac{8}{5}nL$.
