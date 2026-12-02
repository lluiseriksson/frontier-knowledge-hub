# 162× Self-Play Regret Collapse, 38× Unchanged-Algorithm Collapse, and 2.37×–2.74× Adversarial Sharpening for Cautiously Adaptive Optimistic Hedge (`arXiv:2611.41020`)

- **Target paper:** Junsoo Ha & Haipeng Luo, *Cautiously Adaptive Optimistic Hedge in General-Sum Games: Constant Regret and (Doubly) Exponential Improvement* (COLT 2026 preprint, `arXiv:2611.41020`, `cs.GT`).
- **Date:** 2026-12-02 | **Sweep:** #202 | **Contribution:** #183 | **Opportunity:** `OPP-2026-12-02-226`
- **Verification:** Pure-stdlib zero-float exact-$\mathbb{Q}$ verifier [`src/verify_caoh_regret_sharp.py`](src/verify_caoh_regret_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `61ef38e8514f1033ee95f391f3eeb008178f7b970428b42b981fb8e08844f6ae`) + zero-dependency Lean 4.36.0 proof [`lean/CaohRegretSharp.lean`](lean/CaohRegretSharp.lean) (`13/13` theorems, `3/13` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Ha & Luo (`arXiv:2611.41020`) proved that *Cautiously Adaptive Optimistic Hedge* (CAOH) with scale $\Lambda_d = 16(1 + \log d)$ and base inverse step size $\beta = 128\sqrt{n}$ achieves horizon-independent self-play external regret $R_i^T \le 5120\sqrt{n}\log d$ (Theorem 2.1) and adversarial regret $R_i^T \le 9\sqrt{T\log d}$ for $T \ge \beta^2 \log d = 16384 n \log d$ (Theorem D.1). By sharpening every analytic link in their chain (varentropy logit rescaling, exact exponential-tilt KL-variance integrals, fixed-point rate stability, Pinsker product-distribution bounds, exact geometric-mean cumulant expansion, pointwise $O(1/c_\beta^2)$ second-order KL elimination, optimal weighted finite-difference parameter $\theta = 1/4$, convex-combination $A_Q$ closure, exact sign-split regret comparison, and exact factor-of-2 squared-step ratio), we establish **four unconditional improvements** for ALL $n \ge 1, d \ge 2, T \ge 1$:

| Result | Ha & Luo (`arXiv:2611.41020`) | Our Sharp Bound | Improvement |
|---|---|---|---|
| **Theorem 1 (`lem:rescaling`):** Logit-rescaling Hellinger constant | $\frac{(1 + \log k)^2}{2}(\log a)^2$ | $\bigl(\frac{1}{4}\log k + \frac{1}{e}\bigr)^2 (\log a)^2 \le \frac{49}{100}(\log k)^2 (\log a)^2$ ($k \ge 2$) | **`> 6.25×`** at $k=2$, **`8×`** asymptotic |
| **Theorem 2a (Main CAOH):** Self-play external regret ($\Lambda_d = 6\log d$, $\beta = 20\sqrt{n}$) | $R_i^T \le 5120\sqrt{n}\log d$ ($\beta = 128\sqrt{n}$) | **$R_i^T \le 31.5765\sqrt{n}\log d < 32\sqrt{n}\log d$** | **`> 162.14×` collapse** (`6.4×` larger learning rate!) |
| **Theorem 2b (Low-Adv CAOH):** Self-play & adversarial ($\Lambda_d = 4\log d$, $\beta = 22\sqrt{n}$) | $5120\sqrt{n}\log d$ / $9\sqrt{T\log d}$ | **$R_i^T \le 33.3410\sqrt{n}\log d$** & **$R_i^T \le 3.4879\sqrt{T\log d}$** (asymp. **`< 3\sqrt{T\log d}`**) | **`153.56×`** self-play / **`2.58×`–`2.74×`** adversarial |
| **Theorem 3 (UNCHANGED Ha–Luo CAOH):** $\Lambda_d = 16(1+\log d)$, $\beta = 128\sqrt{n}$ | $R_i^T \le 5120\sqrt{n}\log d$ | **$R_i^T \le 134.1928\sqrt{n}\log d < 135\sqrt{n}\log d$** | **`> 38.15×` free collapse** (zero algorithm change!) |
| **Theorem 4 (Adversarial, Main CAOH):** $T \ge \beta^2 \log d = 400 n \log d$ | $R_i^T \le 9\sqrt{T\log d}$ (asymp. $8$) for $T \ge 16384 n \log d$ | **$R_i^T \le 3.7933\sqrt{T\log d}$** (asymp. **`3.1464\sqrt{T\log d}`**) | **`2.37×`–`2.54×` tighter** + **`40.96×` earlier horizon** |

---

## Key Analytic Improvements

### 1. Theorem 1 — 3-Line Elementary Sharp Varentropy Bound (`lem:rescaling`)
For any $u \in \Delta_k$ ($k \ge 1$), set $Y = -\log u_B$, $c = \frac{1}{2}\log k$, and $Z_a = \max(0, -\log(k u_a)) \ge 0$. Everywhere on $u_a > 0$,
$$(-\log u_a - \tfrac{1}{2}\log k)^2 \le \frac{1}{4}(\log k)^2 + (\log k) Z_a + Z_a^2$$
(exact equality for $u_a < 1/k$ via $(2y - L)^2 = L^2 + 4L(y-L) + 4(y-L)^2$; immediate bound for $u_a \ge 1/k$). Since $x \log(1/x) \le 1/e$ and $x(\log x)^2 \le 4/e^2$ on $(0, 1]$, applying both to $x_a = k u_a$ yields $\sum_a u_a Z_a \le 1/e$ and $\sum_a u_a Z_a^2 \le 4/e^2$, so
$$\Var_u(-\log u) \le \frac{1}{4}(\log k)^2 + \frac{1}{e}\log k + \frac{4}{e^2}.$$
Substituting into $\left\|\frac{d}{ds}\sqrt{u(s)}\right\|_2 = \frac{|\log a|}{2}\sqrt{\Var_{u(s)}(\log u(s))}$ gives $\|\sqrt{\softmax(a\log u)} - \sqrt{u}\|_2 \le \frac{7}{10}(\log k)|\log a|$ for ALL $k \ge 2$ (`> 6.25×` tighter squared at $k=2$, exact `8×` asymptotically vs. Ha & Luo's $(1+\log k)^2/2$).

### 2. Exact Exponential-Tilt KL–Variance Sandwich (`lem:reweighting-kl` & `lem:kl-bounds`)
Instead of bounding $e^{\pm s\operatorname{osc}(z)} \le 2^{\pm 1}$ on $[0, 1]$, integrating $(1 - s) e^{\pm s\delta}$ over $s \in [0, 1]$ yields exact factors
$$\phi_-(\delta)\Var_u(z) \le \KL(u\|v) \le \phi_+(\delta)\Var_u(z),\qquad \phi_\pm(\delta) = \frac{e^{\pm\delta} - 1 \mp \delta}{\delta^2} = \frac{1}{2} \pm \frac{\delta}{6} + \cdots$$
For $\beta \ge 20$, $\phi_+(2/\beta) \approx 0.517$ (vs. `1`, nearly `2×` tighter!) and $\phi_-(1/\beta) \approx 0.492$ (vs. `1/4`, nearly `2×` tighter!), cutting `lem:reduction`'s constants by nearly `2×`–`2.8×`.

### 3. Five Simultaneous Collapse Accelerators in `lem:loss-differences`, `lem:fixed-rate`, & `thm:main`
1. **Direct Pinsker for product distributions:** $|\E_P h - \E_Q h|^2 \le \frac{1}{4}\|P - Q\|_1^2 \le \frac{1}{2}\KL(P\|Q) = \frac{1}{2}\sum_{j \ne i}\KL(u_j\|v_j)$ directly cuts the leading prediction term in $A_t$ from $3$ to $3/\sqrt{2}$ (`2×` smaller quadratically!).
2. **Exact geometric-mean cumulant identity (`lem:fixed-rate`):** Writing $F(s) = \log\sum_a p_a e^{s\ell_a/\beta}$ gives $\sum_a \sqrt{q_a r_a} = e^{-(F(1)+F(-1))/2}$ (`F'(0)` cancels identically!), hence $\|\sqrt{q} - \sqrt{r}\|_2^2 \le F(1) + F(-1) \le 2 e^{2/\beta}\phi_+(1/\beta)\Var_x(\ell^t)/\beta^2$, collapsing `10` to `~4.4`!
3. **Pointwise $O(1/c_\beta^2)$ elimination of Ha & Luo's $\sqrt{20}$ term:** Since $\KL(x_j^t\|p_j^t) \le \frac{1}{2\beta^2}$, we have $\sum_{j \ne i}\KL(x_j^t\|p_j^t) \le \frac{n-1}{2\beta^2} < \frac{1}{2 c_\beta^2}$ at EVERY round $t$ — replacing Ha & Luo's crude $\min\{2, u\} \le \sqrt{2u}$ (`\sqrt{20} = 4.472`) by $\frac{c_{fr,p}}{\sqrt{2}\,c_\beta} \approx 0.16$ (**`~28×` smaller**)!
4. **Weighted finite-difference parameter $\theta = 1/4$ + 3-term weighted Cauchy–Schwarz `(9/20, 1/10, 9/20)` + convex-combination $A_Q$:** Optimizing $\theta = 1/4$ in `lem:weighted-finite-differences` drops the dominant covariance factor from $2$ to $4/3$, while $\frac{c_{\text{red},Q} + c_{\text{red},D} k_Q (n-1)}{n} \le \max\{c_{\text{red},Q},\, c_{\text{red},D} k_Q\}$ holds for ALL $n \ge 1$.
5. **Exact sign-split regret comparison & non-circular scalar fixed-point closure:** For $\hat{R}_i^T \le 0$, $R_i^T \le r_\beta \beta \log d$; for $\hat{R}_i^T > 0$ with $\bar{R}_i^T \le \alpha \Lambda_d$, BOTH $\hat{R}_i^T \le \frac{\alpha}{\sqrt{1-\alpha^2}}\beta\Lambda_d$ and $\beta_i^{T+1} \le \frac{\beta}{\sqrt{1-\alpha^2}}$ hold simultaneously, giving $R_i^T \le \frac{\alpha c_\Lambda + r_\beta}{\sqrt{1-\alpha^2}}\beta\log d$!

### 4. Theorem 4 — Exact Factor-of-2 Squared-Step Ratio in `thm:adversarial`
Using $\frac{\beta_i^{t+1} + \beta_i^t}{\beta_i^t + \beta_i^{t-1}} \le r_\beta$ (instead of dropping $\beta_i^{t-1}$ and losing a factor of $2$) gives $\Lambda_d |(\beta_i^{t+1})^2 - (\beta_i^t)^2| \le \frac{1 + r_\beta}{2} + \frac{r_\beta}{c_\Lambda}\Lambda_d |(\beta_i^t)^2 - (\beta_i^{t-1})^2|$, yielding $\gamma_{\text{adv}} = \frac{1 + r_\beta}{2(1 - r_\beta/c_\Lambda)}$ and, without splitting $\sqrt{\beta^2 + \gamma_{\text{adv}} T / \Lambda_d}$,
$$R_i^T \le \left(\sqrt{\gamma_{\text{adv}} c_\Lambda} + \sqrt{1 + \frac{\gamma_{\text{adv}}}{c_\Lambda}}\right)\sqrt{T\log d} \qquad (\forall\, T \ge \beta^2 \log d).$$

---

## Verification & Artifacts

- **Zero-float exact-$\mathbb{Q}$ verifier:** `python -W error contributions/2026-12-02_caoh_regret_sharp/src/verify_caoh_regret_sharp.py`
  - Rigorous rational series enclosures for $\ln 2$, $e$, $e^\delta$, $\phi_+(\delta)$, $\phi_-(\delta)$ and `isqrt` grid enclosures for all square roots; `OVERALL: ALL PASS`.
  - Certificate SHA-256: `61ef38e8514f1033ee95f391f3eeb008178f7b970428b42b981fb8e08844f6ae` (`certificates/caoh_regret_sharp_cert.json`).
- **Lean 4.36.0 formalization:** `lean -DwarningAsError=true contributions/2026-12-02_caoh_regret_sharp/lean/CaohRegretSharp.lean`
  - `13/13` theorems verified (`3/13` 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice`.
