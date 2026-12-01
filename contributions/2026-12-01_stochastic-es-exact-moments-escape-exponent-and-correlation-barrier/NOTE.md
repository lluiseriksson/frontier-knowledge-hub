# Exact Fractional Exit-Time Moments, Escape-Probability Exponent, Bessel Extinction Law, and Universal Correlation Barrier for Stochastic Evolutionary Stability (`arXiv:2611.41637`)

**Target preprint:** Dhaker Kroumi, *Stochastic Evolutionary Stability under Random Payoffs: Beyond First-Order Invasion Tests*, `arXiv:2611.41637` (Nov 2026).  
**Author:** Lluis Eriksson (`editor@airr.science`) — CC-BY-4.0 (note), MIT (code & Lean 4).

---

## Summary of Strengthenings

Kroumi (`arXiv:2611.41637`) completes the classification of stochastic evolutionary stability (SES) for symmetric random-payoff matrix games at the degenerate tied-mutant boundary ($Q(y, x^*) = 0, H(y, x^*) = 0, V(y, x^*) > 0$): attraction holds iff $K(y, x^*) > 0$ (with logarithmic rate $\log q_t / \log t \to -1/2$, noting in `Section 6` that *"the last limit gives the exponent of $t$ but not the prefactor"*), while escape occurs a.s. when $K \le 0$ with finite mean exit time iff $K < -V$ (`Result 5(ii)`).

We establish four exact, formally verified strengthenings of the degenerate ($H = 0, V > 0$) theory:

1. **Exact Fractional Exit-Time Moment Threshold $p^* = -\frac{K}{V}$ (Generalizing `Result 5(ii)` to ALL $p > 0$):**
   For the reciprocal odds $w_{t+1} - w_t = \frac{w_t(\beta - \alpha)}{w_t + \alpha}$ (with $\nu_1(w) = \frac{K + V/2}{w} + O(w^{-2})$ and $\nu_2(w) = V + O(w^{-1})$), the power-Lyapunov drift satisfies the exact identity
   $$\mathbb{E}\bigl[w_{t+1}^{2p} - w_t^{2p} \mid w_t = w\bigr] = 2p\bigl(K + pV\bigr)w^{2p-2} + O(w^{2p-3}).$$
   By Lamperti/AIM passage-time criteria, for every escaping tied mutant ($K \le 0, V > 0$) and every $p > 0$:
   $$\mathbb{E}_{q_0}[\tau_\varepsilon^p] < \infty \quad\text{if } p < -\frac{K}{V}, \qquad \mathbb{E}_{q_0}[\tau_\varepsilon^p] = \infty \quad\text{if } p \ge -\frac{K}{V}.$$
   Setting $p = 1$ recovers `Result 5(ii)` ($K < -V$), while $p = 2$ yields the **exact finite-variance threshold** $K < -2V$. In Kroumi's `Example 3` (`Section 5.3`), the exact moment exponent is $p^*(s) = -\frac{1}{2} - \frac{1}{8s}$ ($s \in [-1/4, 0)$), giving the complete integer moment ladder $s_m = -\frac{1}{4(2m+1)}$ ($s_1 = -1/12$ for finite mean, $s_2 = -1/20$ for finite variance, etc.).

2. **Exact Escape-Probability Power-Law Exponent $\theta^* = \frac{2K}{V}$ & Pure-Mutant Asymmetry (`Result 4`):**
   In the degenerate attracting regime ($H = 0, K > 0$), the stopped power process $z_t^\theta$ obeys
   $$\mathbb{E}\bigl[z_{t+1}^\theta - z_t^\theta \mid \mathcal{F}_t\bigr] = \theta\left(\frac{\theta V}{2} - K\right) z_t^{\theta + 2} + O(z_t^{\theta + 3}) = \left[\frac{V}{2}\left(\theta - \frac{K}{V}\right)^2 - \frac{K^2}{2V}\right] z_t^{\theta + 2} + O(z_t^{\theta + 3}).$$
   Hence $z_t^\theta$ is a local supermartingale iff $0 < \theta < \theta^* := \frac{2K}{V}$ (with maximal drift $-\frac{K^2}{2V}$ at $\theta = \frac{K}{V}$) and a local submartingale for $\theta > \theta^*$, pinning the exact local escape probability exponent:
   $$\lim_{q_0 \to 0^+} \frac{\log \mathbb{P}_{q_0}(\tau_\varepsilon < \infty)}{\log q_0} = \frac{2K(y, x^*)}{V(y, x^*)}.$$
   In `Example 3`, $\theta^*(s) = 1 + \frac{1}{4s}$, revealing an **exact $q_0$-factor asymmetry** between the two attracted pure mutants: $\theta^*(+1/2) = \frac{3}{2}$ (superlinear escape suppression $O(q_0^{3/2})$) vs. $\theta^*(-1/2) = \frac{1}{2}$ (sublinear $O(q_0^{1/2})$).

3. **Exact Inverse-Nakagami / Bessel Extinction Law & Variance-Free $\frac{1}{2K}$ Mean-Square Limit (Resolving `Section 6`'s Prefactor Question):**
   Since $\frac{2w\nu_1(w)}{\nu_2(w)} \to 1 + \frac{2K}{V} > 1$, the transient Lamperti invariance principle gives $w_t/\sqrt{Vt} \xrightarrow{d} \sqrt{2 G_{1+K/V}}$ on $\{\tau_\varepsilon = \infty\}$ (Bessel dimension $d_{\mathrm{eff}} = 2 + \frac{2K}{V} > 2$, $G_\kappa \sim \operatorname{Gamma}(\kappa, 1)$), explaining why $\sqrt{t}\,q_t$ converges to a non-degenerate inverse-Nakagami law rather than a deterministic constant. Crucially, the limiting second moment satisfies the **exact variance-free identity**
   $$\lim_{t \to \infty} \mathbb{E}\bigl[t\, q_t^2 \mid \tau_\varepsilon = \infty\bigr] = \frac{\Gamma(K/V)}{2V\,\Gamma(1 + K/V)} = \frac{1}{2K}$$
   (in which $V$ cancels identically!), while whenever $\beta(t) \equiv 1$ (`Examples 1 & 2`), $2K + 2H = V$ identically, forcing $K = V/2$, $d_{\mathrm{eff}} = 3$ (exact 3D Bessel / Maxwell–Boltzmann law), $\theta^* = 1$, and unconditional impossibility of escape.

4. **Universal Correlation Barrier $\operatorname{Corr}(\alpha, \beta) > \sqrt{1 - \frac{1}{4p^2}}$ for Finite Exit-Time Moments:**
   From the exact AM–GM identity
   $$\bigl((2p+1)\sigma_\alpha^2 + (2p-1)\sigma_\beta^2\bigr)^2 - 4(4p^2 - 1)\sigma_\alpha^2\sigma_\beta^2 = \bigl((2p+1)\sigma_\alpha^2 - (2p-1)\sigma_\beta^2\bigr)^2 \ge 0 \qquad \left(p \ge \tfrac{1}{2}\right),$$
   any degenerate ($H = 0$) escaping mutant with $K < -p V$ (finite $p$-th exit-time moment) MUST satisfy
   $$\operatorname{Corr}(\alpha, \beta) > \sqrt{1 - \frac{1}{4p^2}}.$$
   - Finite mean exit time ($p = 1$, `Result 5(ii)`) **strictly requires** $\operatorname{Corr}(\alpha, \beta) > \frac{\sqrt{3}}{2} \in (0.86602, 0.86603)$.
   - Finite exit-time variance ($p = 2$) **strictly requires** $\operatorname{Corr}(\alpha, \beta) > \frac{\sqrt{15}}{4} \in (0.96824, 0.96825)$.
   - Every uncorrelated or negatively correlated environment ($\operatorname{Cov}(\alpha, \beta) \le 0$) obeys $2K + V = 2\operatorname{Var}(\alpha) - 2\operatorname{Cov}(\alpha, \beta) \ge 0$, so $K \ge -\frac{1}{2}V$ ($p^* \le \frac{1}{2}$) unconditionally — forbidding even $\mathbb{E}_{q_0}[\tau_\varepsilon^{1/2}] < \infty$!

---

## Verification Artifacts

- **Exact-$\mathbb{Q}$ zero-float Python verifier:** [`src/verify_stochastic_es_sharp.py`](src/verify_stochastic_es_sharp.py) — pure stdlib (`AST 0/0/0`, `python -W error`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization:** [`lean/StochasticESSharp.lean`](lean/StochasticESSharp.lean) — zero external dependencies, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all 7 headline theorems.

---

## Scope & Attribution

The discrete-generation random-payoff evolutionary stability framework, tie rigidity (`Result 2`), degenerate SES characterization (`Results 4–6`), and all three matrix-game examples are due to D. Kroumi (`arXiv:2611.41637`). Our fractional-moment and Bessel-law extensions use the standard bounded-increment Lamperti passage-time and invariance-principle criteria (Aspandiiarov–Iasnogorodski–Menshikov 1996; Denisov–Korshunov–Wachtel 2025) applied directly to Kroumi's exact reciprocal-odds recursion `(eq:zeroH_reciprocal_increment)`.
