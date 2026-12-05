# Cycle #555 — Classical Lindelöf Hypothesis and Zero Density for General Dirichlet Series

- **arXiv:** [`2611.34587`](https://arxiv.org/abs/2611.34587) ([math.NT])
- **Author:** János Pintz (HUN-REN Alfréd Rényi Institute of Mathematics, Budapest)
- **Domain:** Analytic Number Theory / Dirichlet Series / Zero-Density Estimates
- **Slug:** `pintz_lindelof_dirichlet_density`

## Paper Summary & Audit Notes

Pintz applies Montgomery's zero-detection method paired with Halász's quadratic-form device to general Dirichlet series $F(s) = \sum_{n=1}^\infty a_n n^{-s}$ in class $\mathcal{F}$ (regular on $\sigma \ge 1/2$ except finite-order pole at $s=1$, weak growth $\ll_\varepsilon e^{|s|^\varepsilon}$, Ramanujan condition $a_n, a^*(n) \ll n^\varepsilon$, and $L^2$-mean bound $\int_{-T}^T |F(\frac{1}{2}+it)|^2 dt \ll_\varepsilon T^{1+\varepsilon}$):

1. **Main Conditional Result (`Thm. 1`, Unconditional Implication):**
   - Assuming $\mathrm{LH}(\theta)$ for the Riemann zeta function ($\zeta(\sigma + it) \ll_\varepsilon (|t|+2)^\varepsilon$ for $\sigma \ge \theta$), every $F \in \mathcal{F}$ satisfies the **Density Hypothesis** $N_F(\sigma, T) \ll_\varepsilon T^{2(1-\sigma)+\varepsilon}$ for all $\sigma > (1 + \theta)/2$.
   - Specifically: $\theta = 7/8 \implies \sigma > 15/16$, $\theta = 1/2 \implies \sigma > 3/4$ (`Cor. 1`), improving Halász–Turán (1969) which required Lindelöf on *both* $\zeta$ and $F$, and improving Pintz (2026) (`\sigma > 9/10` unconditionally).
   - **Applications (`Sec. 4`):** Extends directly to Beurling number systems satisfying Broucke–Hilberdink mean-value asymptotics (`Cor. 2`), and to Selberg class functions of degree $d \le 2$ (`Cor. 3`, using Montgomery–Vaughan and Kaczorowski–Perelli for $1/F$).
2. **Core Halász Splitting (`Eqs. 3.17–3.20`):**
   - For $T^\delta$-separated zeros $\varrho_k = 1 - \eta_k + i\gamma_k$ ($\eta_k \le \eta = 1 - \sigma$) and mollifier $M_X(s) = \sum_{n \le X} a_n^* n^{-s}$, the product $G(s) = F(s)M_X(s)$ cancels $b_n = 0$ on $1 < n \le X$ (`b_1 = 1`).
   - Class $\mathcal{R}_1$ (large boundary integral on $\operatorname{Re} s = 1/2$) is bounded by the $L^2$ mean value hypothesis: $|\mathcal{R}_1| \ll T^{2\eta + \delta + \varepsilon}$.
   - Class $\mathcal{R}_2$ uses Halász's trick splitting $b_n \nu(n) n^{-\varrho_k} = d_n e_n^{(k)}$ with kernel $\nu(n) = e^{-n/T} - e^{-n/X_1}$, giving $K_2^2 \ll T^{o(1)} \{ K_2(K_2-1) T^{\theta + 1 - 2\sigma + o(1)} + K_2 \mathcal{L}^c T^{2\eta} \}$. Since $\sigma > (1+\theta)/2 \iff \theta + 1 - 2\sigma < 0$, the off-diagonal term shrinks below $o(K_2^2)$, leaving $K_2 \ll T^{2\eta + o(1)}$.
3. **Audit & Typographical Flags (`Consequencses.tex`):**
   - **RH Dependency Flag (`ll. 57–62, 148`):** While `Thm. 1` ($\mathrm{LH}(\theta) \implies \mathrm{DH}((1+\theta)/2)$) is a rock-solid conditional implication, prose on `l. 62` and `l. 148` declares $\sigma > 3/4$ "unconditionally true" by citing an unverified announcement of a Lean-verified proof of RH.
   - **Typos Observed:** `l. 105` says "possible pole ... at $s = 0$" when `l. 186–187` correctly puts the pole of $F$ at $s = 1$ (so the shifted integrand $F(\varrho_k + s)\dots$ has its pole at $s = 1 - \varrho_k$, regular at $s=0$); `Eq. (3.12)` (`l. 225`) writes $+n/X_1$ instead of $-n/X_1$ (corrected at `l. 234`); `l. 207` duplicates $\gamma_k - \mathcal{L}^2$ in the upper integral limit.

## Verification Artifacts

- [`PintzLindelofDirichletDensity.lean`](PintzLindelofDirichletDensity.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_pintz_lindelof_dirichlet_density.py`](verify_pintz_lindelof_dirichlet_density.py): Pure-stdlib exact `Fraction`/`int` verifier (`python3 -W error`, zero floats) testing Dirichlet inverse $M_X(s) F(s)$ cancellation $b_n = 0$ ($2 \le n \le X$) on Möbius and completely multiplicative coefficients, exact threshold strips $(1+\theta)/2$ across $7/8, 1/2, 11/12$, Halász quadratic bootstrap extraction, and $T^\delta$-separated zero-count inequalities.
