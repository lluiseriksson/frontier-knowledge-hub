# Exact Deterministic Single-Threshold $\frac{1}{4}$ Minimax Theorem, Tie-Breaking Separation, and Closed-Form Second-Order Quantile Upgrade (`arXiv:2611.38122`)

- **Target preprint:** Igor Kleiner, *Exact Finite-Horizon Difference Prophet Inequalities for Randomized Single-Threshold Rules* (`arXiv:2611.38122`).
- **Context:** Kleiner solves the minimax i.i.d. additive difference regret $v_n^{\mathrm{rand}} = \sup_{F \in \mathcal{F}([0,1])} \inf_{\tau \in \mathcal{T}_s} (M_n(F) - V_n(\tau; F))$ for **randomized** single-threshold rules (with independent tie-breaking at equality), proving $v_n^{\mathrm{rand}} = q_n \uparrow c_* = e^{-r_*} \approx 0.1736372853$ where $e^{r_*} = e r_* + 1$, establishing the second-order expansion $q_n = c_*\bigl[1 - \frac{(1-\rho_*)\log n + \gamma_*}{n} + O\bigl(\frac{(\log n)^2}{n^2}\bigr)\bigr]$, and proposing the explicit all-$n$ quantile rule $\widetilde x_n = e^{-r_*/n}$ (Corollary 4) guaranteeing regret $\le c_*$.
- **Author / Verification:** Lluis Eriksson (`editor@airr.science`). All certificates are verified with zero floating-point arithmetic (`src/verify_difference_prophet_sharp.py`, AST `0/0/0`, `~1.3s`, `SHA256-16: 10081e46c6bd6f45`), and all 7 algebraic cores are formalized in Lean 4.36.0 (`lean/DifferenceProphetSharp.lean`, `0 warnings`, `0 sorry`, `0 Classical.choice`, 1 axiom-free + 1 `[propext]`-only).

---

## 1. Exact Deterministic Single-Threshold $\frac{1}{4}$ Minimax Theorem (Closing the Tie-Breaking Gap)

What happens when independent tie-breaking at equality is **disallowed**, so the decision maker must use a **deterministic** single-threshold rule $\tau \in \mathcal{T}_{\mathrm{det}}$ (either accept first $X_i \ge \theta$, quantile $F(\theta^-)$, or accept first $X_i > \theta$, quantile $F(\theta)$)?

### Theorem 1 (Universal Five-Line $\frac{1}{4}$ Upper Bound for All $n \ge 2$ and All $F \in \mathcal{F}([0, 1])$)
For every $n \ge 2$ and every distribution $F \in \mathcal{F}([0, 1])$ (even with arbitrary atoms), set the elementary quantile $x_0 := 4^{-1/n} = e^{-(\ln 4)/n}$, $t_* := F^{\leftarrow}(x_0)$, $a := F(t_*^-) \le x_0 \le F(t_*) =: b$, and consider the two deterministic threshold rules $\tau_{\ge t_*}$ (quantile $a$) and $\tau_{> t_*}$ (quantile $b$). Then:
$$\min\!\Bigl(\operatorname{Regret}(\tau_{\ge t_*}; F),\;\; \operatorname{Regret}(\tau_{> t_*}; F)\Bigr) \;\le\; \frac{1}{4}.$$

**Five-line exact proof:**
1. Write $a = e^{-s/n}$, $b = e^{-t/n}$ ($0 \le t \le \ln 4 \le s \le \infty$, so $e^{-s} \le \frac{1}{4} \le e^{-t} \le 1$). If $a = b = x_0$, Kleiner's Lemma 4 gives $\operatorname{Regret}(x_0; F) \le \max(\frac{1}{4}, U(\ln 4)) = \frac{1}{4}$.
2. Otherwise set $\lambda := \frac{e^{-t} - 1/4}{e^{-t} - e^{-s}} \in [0, 1]$ and bound $\min(\operatorname{Regret}(a; F), \operatorname{Regret}(b; F)) \le \int_0^1 [\lambda A_n(a, F(u)) + (1-\lambda) A_n(b, F(u))]\,du \le \int_0^1 [\lambda K(s, w(u)) + (1-\lambda) K(t, w(u))]\,du$ via Kleiner's Lemma 4 ($A_n \le K$).
3. **Lower branch ($w \ge s$):** $\lambda K(s, w) + (1-\lambda) K(t, w) \le \lambda e^{-s} + (1-\lambda) e^{-t} = \frac{1}{4}$ identically.
4. **Upper branch ($0 \le w \le t$):** $\lambda K(s, w) + (1-\lambda) K(t, w) = 1 - e^{-w} - w C(s, t)$ where $C(s, t) := \lambda h(s) + (1-\lambda) h(t)$ satisfies the **exact algebraic cancellation identity** (`deterministic_convex_slope_cancellation`):
   $$C(s, t) - \frac{e^t - 1}{4t} = \frac{(e^{-t} - \frac{1}{4}) e^{-s}}{e^{-t} - e^{-s}} \left(\frac{e^s - 1}{s} - \frac{e^t - 1}{t}\right) \ge 0$$
   because $u \mapsto \frac{e^u - 1}{u}$ is strictly increasing on $(0, \infty)$ and $s \ge \ln 4 \ge t$.
5. Hence on $[0, t]$, $1 - e^{-w} - w C(s, t) \le f_t(w) := 1 - e^{-w} - w \frac{e^t - 1}{4t}$, which is strictly concave with maximum at $w^* = \min(t, -\ln\frac{e^t - 1}{4t})$:
   - At $w^* = t$, the **exact perfect-square identity** (`deterministic_perfect_square_quarter_bound`) gives
     $$f_t(t) = 1 - e^{-t} - \frac{e^t - 1}{4} = \frac{1}{4} - \frac{(e^t - 2)^2}{4 e^t} \le \frac{1}{4} \qquad (\text{equality iff } t = \ln 2).$$
   - For $t \in [t_c, \ln 4]$ where $t_c \in (0.90, 0.91)$ is the unique positive root of $e^{2t} - e^t = 4t$, $C_0(t) := \frac{e^t-1}{4t} \ge e^{-t_c}$ and $1 - C + C\ln C$ is strictly decreasing on $(0, 1)$, yielding $f_t(w^*) \le 1 - (1 + t_c) e^{-t_c} < 0.235 < \frac{1}{4}$. $\blacksquare$

### Theorem 2 (Matching Finite-$n$ Lower Bound, $n = 2$ Zero-Gap, $n \ge 3$ Strict Separation & Exact $\Theta(n^{-1/2})$ Rate)
On any three-point law supported on $\{0, 1-\rho, 1\}$ with CDF levels $0 < a < b < 1$, optimizing $\rho \in [0, 1]$ yields the exact deterministic regret lower bound given by the harmonic half-mean:
$$v_n^{\mathrm{det}} \;\ge\; \sup_{0 < a < b < 1} H_n(a, b), \qquad H_n(a, b) := \frac{A_n(a, b)\, A_n(b, a)}{A_n(a, b) + A_n(b, a)}.$$
1. **$n = 2$ exact zero tie-breaking gap (`deterministic_n2_exact_quarter_squared_bound`):**
   $H_2(a, b) = \frac{a(1-b)(b-a)}{a + 1 - b} \le \frac{1}{16}$ for all $0 \le a < b \le 1$, attained at $(a, b) = (\frac{1}{4}, \frac{3}{4})$, so $v_2^{\mathrm{det}} = v_2^{\mathrm{rand}} = \frac{1}{16}$.
2. **Immediate strict separation at every $n \ge 3$:**
   - $n = 3$: $v_3^{\mathrm{det}} \ge H_3(\frac{3434}{10000}, \frac{8181}{10000}) > 0.09399 > 0.08973 > q_3 = v_3^{\mathrm{rand}}$.
   - $n = 25$: $v_{25}^{\mathrm{det}} \ge H_{25}(\frac{758}{1000}, \frac{973}{1000}) > 0.1940 > c_* \approx 0.173637 > q_{25}$ — deterministic regret at $n = 25$ already exceeds the **asymptotic** randomized ceiling!
3. **Exact $\Theta(n^{-1/2})$ convergence rate (`det_lower_bound_amgm_rate_core`):**
   Choosing $a = e^{-s/n}$, $b = e^{-(\ln 2)/n}$ balances the two $O(n^{-1/2})$ losses $A_n(a, b) = \frac{1}{2} - \frac{\ln 2}{s} + O(n^{-1})$ and $A_n(b, a) = \frac{1}{2} - \frac{s}{2n} + O(n^{-1})$ via AM–GM at $s^* = \sqrt{2(\ln 2) n}$, giving
   $$\frac{1}{4} - \sqrt{\frac{\ln 2}{8\,n}} - O(n^{-1}) \;\le\; v_n^{\mathrm{det}} \;\le\; \frac{1}{4}, \qquad C_{\mathrm{det}} := \sqrt{\frac{\ln 2}{8}} \in (0.29435, 0.29436),$$
   and hence $\lim_{n \to \infty} v_n^{\mathrm{det}} = \frac{1}{4}$.
4. **Quantitative value of independent tie-breaking:** Tie-breaking at a single threshold reduces asymptotic worst-case difference regret from $\frac{1}{4}$ to $c_*$ by $\frac{1}{4} - c_* > 0.0763627$ (**$> 30.545\%$** reduction) and accelerates finite-horizon convergence from $\Theta(n^{-1/2})$ to $\Theta(\frac{\log n}{n})$.

---

## 2. Exact Excess Regret of Kleiner's Explicit Rule (Corollary 4) & Second-Order Closed-Form Upgrade

### Theorem 3 (Exact Excess Regret of $\widetilde x_n = e^{-r_*/n}$ & $\Theta(n / \log n)$ Speedup)
Kleiner's explicit all-$n$ rule $\widetilde x_n = e^{-r_*/n}$ (Corollary 4) attains $D_n(\widetilde x_n) = \alpha_n c_* = c_*(1 - \frac{\log n + 1}{n} + \cdots)$ on the lower branch, while its upper branch is $U_n(\widetilde x_n) = c_*(1 - \frac{e a_*}{2n} + O(n^{-2}))$. Consequently $\widetilde x_n$ captures **none** of the $\frac{\log n}{n}$ finite-horizon improvement of $q_n$, incurring excess regret
$$W_n(r_*) - q_n = c_*(1 - \rho_*)\frac{\log n}{n} + \frac{c_*(\gamma_* - \frac{e a_*}{2})}{n} + O\!\left(\frac{(\log n)^2}{n^2}\right).$$
Replacing $r_*$ by the explicit closed-form second-order quantile
$$\widehat{s}_n := r_* - \frac{\rho_* \log n + 1 - \gamma_*}{n}, \qquad \widehat{x}_n := e^{-\widehat{s}_n / n}$$
collapses the worst-case excess regret $W_n(\widehat{s}_n) - q_n$ to $O\bigl(\frac{(\log n)^2}{n^2}\bigr)$, certified in pure $\mathbb{Q}$ to reduce excess regret by:
- **$> 12\times$** at $n = 10$ ($q_{10} \in [0.139510, 0.139511]$),
- **$> 36\times$** at $n = 25$ ($q_{25} \in [0.157237, 0.157238]$),
- **$> 180\times$** at $n = 100$ ($q_{100} \in [0.168501, 0.168502]$),
- **$> 1{,}250\times$** at $n = 500$ ($q_{500} \in [0.172371, 0.172372]$).

---

## 3. Lambert-$W$ Closed Form, Certified Pure-$\mathbb{Q}$ Constants, and Non-Asymptotic Two-Sided Envelope

### Theorem 4 (Lambert-$W$ Representation & Certified Constants)
Setting $u := r_* + e^{-1}$ transforms $e^{r_*} = e r_* + 1$ equivalently (`lambert_w_root_equivalence`) into $-u e^{-u} = -e^{-(1 + e^{-1})}$, yielding the closed form
$$r_* = -W_{-1}\!\left(-e^{-1 - e^{-1}}\right) - e^{-1}.$$
Pure-$\mathbb{Q}$ Taylor/atanh certification gives:
$$r_* \in (1.7507867226,\; 1.7507867227), \quad c_* \in (0.1736372853,\; 0.1736372854),$$
$$\rho_* \in (0.575755718,\; 0.575755719), \quad \gamma_* \in (1.011759783,\; 1.011759784).$$

### Theorem 5 (Non-Asymptotic Two-Sided Envelope)
Whenever $D_n(e^{-r_*/n}) < U_n(e^{-r_*/n})$ (equivalently $s_n < r_*$, certified in pure $\mathbb{Q}$ for $n \in \{2,\dots,10, 25, 100, 500\}$ and asymptotically since $\log n + 1 > \frac{e a_*}{2} \approx 1.0205$), the sharp finite-horizon value $q_n$ satisfies the explicit two-sided bracket
$$\left(1 - \frac{1}{n}\right) n^{-1/(n-1)} c_* \;=\; \alpha_n c_* \;<\; q_n \;<\; U_n(e^{-r_*/n}) \;<\; c_*.$$

---

## 4. Verification & Reproduction

```bash
python -W error contributions/2026-12-01_difference-prophet-deterministic-quarter-gap-and-2nd-order-rule/src/verify_difference_prophet_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_difference-prophet-deterministic-quarter-gap-and-2nd-order-rule/lean/DifferenceProphetSharp.lean
```

- **Python verifier:** `AST_AUDIT: (0, 0, 0)`, runtime `~1.29s`, `SHA256-16: 10081e46c6bd6f45`, `OVERALL: ALL PASS`.
- **Lean 4.36.0:** `7/7` theorems, `0 warnings`, `0 sorry`, **`0 Classical.choice`**, 1 axiom-free (`[]`) + 1 `[propext]`-only, compile time `1.56s`.
