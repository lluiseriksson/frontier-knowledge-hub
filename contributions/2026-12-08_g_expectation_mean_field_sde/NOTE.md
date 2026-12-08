# Notes on arXiv:2612.07529 — Mean-Field Approximation and Chronological Independence under $G$-Expectation

- **arXiv ID:** `2612.07529`
- **Title:** *Mean-field approximation under $G$-expectation*
- **Authors:** Rainer Buckdahn, Juan Li, Shige Peng, Wei Peng
- **Domain:** Nonlinear Expectations / McKean-Vlasov SDEs / $G$-Brownian Motion (`math.PR`)

## Core Mathematical Structure Verified

1. **Sublinear Expectation Axioms & Ambiguity Interval (`sec2-1`, `th4-2`):**
   A sublinear expectation $\hat{\mathbb{E}}[\cdot]$ satisfies monotonicity, constant preservation $\hat{\mathbb{E}}[c]=c$, sub-additivity $\hat{\mathbb{E}}[X+Y] \le \hat{\mathbb{E}}[X]+\hat{\mathbb{E}}[Y]$, and positive homogeneity $\hat{\mathbb{E}}[\lambda X] = \lambda \hat{\mathbb{E}}[X]$ ($\lambda \ge 0$). Combining constants and sub-additivity gives $-\hat{\mathbb{E}}[-X] \le \hat{\mathbb{E}}[X]$, while zero-ambiguity random variables ($\hat{\mathbb{E}}[Y] = -\hat{\mathbb{E}}[-Y]$) restore exact additivity $\hat{\mathbb{E}}[X+Y] = \hat{\mathbb{E}}[X]+\hat{\mathbb{E}}[Y]$. In Theorem `th4-2`, the limiting distribution functional is:
   $$\mathbb{F}_{\xi}(\varphi, \psi) = \sup_{P \in \mathcal{P}} \psi(\mathbb{E}_P[\varphi(\xi)]) = \sup_{y \in [-\hat{\mathbb{E}}[-\varphi(\xi)], \hat{\mathbb{E}}[\varphi(\xi)]]} \psi(y).$$

2. **Chronological Asymmetry of Peng's Independence (`def2.3`, `def2.4`):**
   $Y \perp X$ under $\hat{\mathbb{E}}$ means $\hat{\mathbb{E}}[\varphi(X,Y)] = \hat{\mathbb{E}}[\hat{\mathbb{E}}[\varphi(x,Y)]|_{x=X}]$. Unlike classical probability, $Y \perp X$ does **not** imply $X \perp Y$: taking the worst-case covariance/variance selection conditioned on past generations preserves asymmetry unless variables have degenerate ambiguity. For tagged particles (`th4-3`), empirical averaging must run over future generations rather than past generations.

3. **Orthogonal Cross-Term Collapse & $N^{-1/2}$ Mean-Field Convergence (`th3-1`, `IV-2`, `th4-2`):**
   Chronological martingale increments $\zeta^{i,N}_t$ satisfy $\hat{\mathbb{E}}[\zeta^{i,N}_t \zeta^{k,N}_t] = \hat{\mathbb{E}}[-\zeta^{i,N}_t \zeta^{k,N}_t] = 0$ ($i \ne k$), collapsing the $N^2$-term empirical variance:
   $$\hat{\mathbb{E}}\!\left[\left|\frac{1}{N}\sum_{i=1}^N \zeta^{i,N}_t\right|^2\right] = \frac{1}{N^2}\hat{\mathbb{E}}\!\left[\sum_{i=1}^N |\zeta^{i,N}_t|^2\right] \le \frac{C}{N},$$
   and combining with Cauchy-Schwarz $d(F_{m^N_s}, F_{\overline{m}^N_s})^2 \le (\frac{1}{N}\sum_{j=1}^N \hat{\mathbb{E}}[|X_s^{j,N}-X_s^j|])^2 \le \frac{1}{N}\sum_{j=1}^N \hat{\mathbb{E}}[|X_s^{j,N}-X_s^j|^2]$ yields the uniform $N^{-1/2}$ metric convergence rate $d(F_{m^N_t}, \mathbb{F}_{X_t^i}) \le C N^{-1/2}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_g_expectation_mean_field.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/GExpectationMeanFieldSde.lean` (`20` constructive `Init`-only theorems in `namespace GExpectationMeanFieldSde`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
