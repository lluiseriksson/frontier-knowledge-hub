# Sharp Dynamical Maximum of the Critical Erdős–Rényi Random Graph (Cycle #1486)

- **Source paper:** `arXiv:2612.07606` (*The Sharp Dynamical Maximum of the Critical Erdős--Rényi Random Graph*, Shankar Bhamidi, Amarjit Budhiraja, Souvik Ray)
- **Verification suite:** [verify_dynamical_er_sharp_max.py](verify_dynamical_er_sharp_max.py) (exact `fractions.Fraction` rank-1 invariants & tail cost identities, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [DynamicalErSharpMax.lean](lean/DynamicalErSharpMax.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For the stationary dynamical critical Erdős–Rényi graph $(G_t^n)_{0 \le t \le 1}$ with edge probability $1/n$ refreshed at rate $1$, let $M_n = \sup_{0 \le t \le 1} |\mathcal{C}_{\max}(G_t^n)|$. Theorem 1.2 resolves Roberts–Şengül's conjecture:
$$\frac{M_n}{n^{2/3}(\log n)^{1/3}} \stackrel{p}{\longrightarrow} \beta^\star = \left(\frac{8}{3}\right)^{1/3}.$$

1. **Exact Cost–Opportunity Threshold Equation ($\beta^{\star 3} = 8/3$):**
   On a single critical graph $\mathrm{ER}(n, 1/n)$, realizing a component of size $\ge \beta n^{2/3}(\log n)^{1/3}$ incurs moderate-deviation rate $\frac{\beta^3}{8}\log n$. Resampling dynamics decorrelate at time scale $n^{-1/3}$, supplying $n^{1/3 + o(1)}$ effective opportunities per unit time interval; balancing $\frac{\beta^3}{8} = \frac{1}{3}$ yields uniquely $(\beta^\star)^3 = \frac{8}{3}$ strictly separating Roberts–Şengül's earlier lower bound $(8/9)^{1/3}$.

2. **Rank-One Weighted Graph $\mathscr{W}(\mathbf{x}, q)$ Envelope & Cauchy–Schwarz Bounds (Theorem 1.3):**
   In the common barely-subcritical core decomposition between $G_t^n$ and $G_{t+h}^n$, core component sizes $\mathbf{x} = (x_1, \dots, x_N)$ obey the Aldous envelope constraints $\bigl|\frac{\sigma_3}{\sigma_2^3}-1\bigr| \le \eta_n$, $A_n \frac{x_{\max}}{\sigma_2} \le \eta_n$, and $\frac{|q - \sigma_2^{-1}|}{A_n} \le \eta_n$ ($\sigma_r = \sum x_i^r$). Exact polynomial inequalities enforce $\sigma_2^2 \le \sigma_1 \sigma_3$, $\sigma_3 \le x_{\max}\sigma_2$, and $\sigma_3/\sigma_2^3 \le x_{\max}/\sigma_2^2$ uniformly across every $\mathbf{x} \in \mathfrak{A}_n^\circ(A_n, \eta_n)$.

3. **Interval-Union Resampling Marginals:**
   Over a partition into intervals of length $\varepsilon_n = n^{-1/3+\delta}$, the union graph keeps edges appearing at least once with probability $p_u = \frac{1}{n} + (1 - \frac{1}{n})(1 - e^{-\varepsilon_n})$, cleanly dominating $\frac{1}{n}$ by $\approx \varepsilon_n(1 - \frac{1}{n})$ while staying strictly within the critical window when $\varepsilon_n \ll n^{-1/3}$.
