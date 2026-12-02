# Weighted Steiner Tree Cover Theorem: Exponent Halving ($14.77 \to 7.56$), Sharp Vertex-Sampling ($3 \to 2$), & Natural-Log Branching

- **Original Paper:** MohammadTaghi Hajiaghayi and Danny Mittal (University of Maryland, College Park), *"Weighted Steiner Tree in Subexponential Time"*, [arXiv:2612.02338](https://arxiv.org/abs/2612.02338) (2026).
- **Author Attribution Policy:** The induced-MSF Cover Theorem (`thm:cover`), the vertex-sampling KKT analogue (`lem:sample`), tame-set superset enumeration (`thm:tame`, `sp:main`, `sp:ineq`), and subexponential algorithms for edge-weighted Steiner Tree and Group Steiner Tree belong to MohammadTaghi Hajiaghayi and Danny Mittal (arXiv:2612.02338). Our contribution sharpens the vertex-sampling lemma, branching potential inequality, and cover-theorem exponent nearly in half while also reducing the host edge budget.

## Summary of New Results

1. **Sharp Vertex-Sampling Lemma (`lem:sample`: $3 \to 2$ & Continuous Pareto Family):**
   Because $|\mathrm{MSF}(R)| \le |R| - 1$ for every nonempty $R$, $\mathbb{E}|\mathrm{MSF}(R)| \le p|S| - (1 - (1-p)^{|S|}) < p|S|$ strictly for every $|S| \ge 1, p > 0$, yielding strict inequality $\mathbb{E}|E(J_R[S])| < |S|/p$. Applying the probabilistic method to $\frac{|R|}{2p|S|} + \frac{|E(J_R[S])|}{2|S|/p}$ (expectation $< 1/2 + 1/2 = 1$) guarantees $R \subseteq S$ with $|R| \le 2p|S|$ and $|E(J_R[S])| \le 2|S|/p$ (cutting both constants from $3$ to $2$, $-33.3\%$), and more generally the Pareto family $(1/\alpha, 1/(1-\alpha))$ for all $\alpha \in (0, 1)$.

2. **Sharp Natural-Log Branching Potential (`sp:ineq`: $4/\ln 2 \to 2$ & $\mu: 4/\eta \to 2/\eta$):**
   Working directly in natural logarithms for $d \ge 4t$, $t \ge 5$, $\eta = \frac{2t\ln(ed/t)}{d} \le 1/2$, and $\mu = 2/\eta$, we prove $\frac{1}{1+\eta} + \frac{\eta}{2} + \Sigma < (1 - \frac{2}{3}\eta) + \frac{\eta}{2} + \frac{\eta}{6} = 1$ (proved universally in Lean 4 via `branching_slack_half_regime`), reducing $\eta$ by factor $2/\ln 2 > 2.885\times$ and halving $\mu$.

3. **Exact 3-Term AM–GM Global Optimization of the Cover Theorem (`thm:cover`: Exponent $14.77 / 17 \to 7.56$):**
   With $\alpha = 1/2$, $p = \beta/L$, $t = \gamma L^2$, $d = L^3$, the host-count exponent coefficient in $\ln q / (n\ln L / L)$ is $2\beta + 2\gamma + \frac{4}{\beta\gamma}$, whose exact 3-term AM–GM global minimum (proved universally via sum-of-squares cubic identity `amgm_3term_cube_bound` in Lean 4) is $6 \cdot 2^{1/3} \approx 7.5595$. At the clean rational point $\beta = \gamma = 5/4$ (valid for all $L \ge 20$, sharper than $L \ge 25$), the exponent drops to $189/25 = 7.560$ (**$-48.8\%$** below the paper's exact $3 + 4/\ln 2 + 6 \approx 14.771$ and **$-55.5\%$** below Section 3.3's $17$), while reducing the host edge budget from $n L^3 + 3 n L$ to $n L^3 + \frac{8}{5} n L$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_steiner_cover_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: df0d5a594f9a2bba`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `SteinerCoverSharp.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `1` ZERO-AXIOM theorem).
