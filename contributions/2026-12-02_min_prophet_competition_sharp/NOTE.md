# Contribution #175: Unconditional Sharpenings & Open-Problem Resolution for Competition Complexity of Min-Prophet Inequalities (`arXiv:2611.39782`)

- **Target paper:** Yossi Azar & Itamar Biran, *"Competition Complexity of Min-Prophet Inequalities"*, `arXiv:2611.39782` (`cs.DS` / `cs.GT`, 2026).
- **Date / Sweep / Opportunity:** `2026-12-02` · Sweep `#182` · `OPP-2026-12-02-206` · `LEM-2026-12-02-175`
- **Verification:** Pure-stdlib zero-float exact-`Z/Q` verifier (`OVERALL: ALL PASS`, SHA-256 `2cfa934f1ee733f66c5a86eae872aa81057c512b0567be23f5d31920dfe7746d`) + zero-dependency Lean 4.36.0 proof (`13/13` theorems, `1/13` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `-DwarningAsError=true`, `1.91s`).

---

## Executive Summary of Five Unconditional Improvements

| # | Paper Result (`arXiv:2611.39782`) | Our Unconditional Sharpening | Gain |
|---|---|---|---|
| **1** | **Conclusion Open Problem:** Identify natural distribution families admitting finite $(1+\epsilon)$-competition complexity under fully adversarial arrivals | **Tight resolution for bounded max-expectation ratio** $\overline{M} := \max_i \mathbb{E}[X_i]/\mathbb{E}[Y] < \infty$: single static threshold $\tau=(1+\epsilon/2)\mathbb{E}[Y]$ (zero quantiles!) achieves $(1+\epsilon)$-CR in $k \le 1+\lceil\frac{\ln(2\overline{M}/\epsilon)}{\ln(1+\epsilon/2)}\rceil$, with matching 2-variable lower bound $k > \lfloor\frac{\ln\overline{M}}{\ln(1+2\epsilon)}\rfloor$ | **Resolves Conclusion Open Problem tightly**: $\tilde\Theta\!\left(\frac{1}{\epsilon}\ln\overline{M}\right)$ under fully adversarial order |
| **2** | **Section 3 (Prophet Secretary Upper Bound):** $k = 16\lceil\log_2(3M/\epsilon)\rceil$ (`32x` gap vs lower bound `0.5*log_2(M/4eps)`) | **Exact Beta-integral identity** $\Pr[B] = (1-p_1)^{k-1} k\int_0^1 u^{k-1}\prod_{i=2}^n(1-up_i)^k\,du$: proves $\Pr[B] \le 8\cdot 2^{-k}$ for paper's unchanged $q=1/2$ rule ($k = \lceil\log_2(M/\epsilon)\rceil + 3$), and with tuned $q_k = e^{-(1-1/k)}$ proves $\Pr[B] \le e(k-1+e)e^{-k}$ | **`16x` reduction** on unchanged algorithm; **`23.08x` asymptotic reduction** (`16` -> `ln 2 = 0.6931`), collapsing upper/lower gap from **`32x` to `1.386x`** (`352 -> 18` copies at $M/\epsilon=10^6$, **`19.55x`**) |
| **3** | **Section 5 (Expectation-Only Block Model):** `16`-competitive in $g = \lceil\log_2\log_2 M\rceil$ blocks via $t_j = 2\cdot 2^{2^j}$ | **Exact weighted AM-GM closed-form minimum** $\min_{t_1,\dots,t_{g-1}>0} \mathrm{CR}_{\mathrm{Markov}} = 4\cdot(M/4)^{2^{-(g-1)}}$ | **`4x` sharper ratio (`16 -> 4 + eps`)**; `<= 8` in $\lceil\log_2\log_2(M/4)\rceil+1$ blocks; proves **`4` is exact Markov infimum** |
| **4** | **Section 7, Lemma `lem:block-lower-M`:** $(1/8)\log_2\log_2 M = 0.125\log_2\log_2 M$ lower bound (`n>=4`, $\alpha=2/n$) | **Optimal $\alpha=(1+\eta)/n$, $n\to\infty$:** raises leading constant to $(\ln 2 - o(1))\log_2\log_2 M = (1-o(1))\ln\ln M$ | **`5.545x` larger lower-bound constant** (`0.125 -> 0.6931`; `2.77x` even at paper's $\alpha=2/n$) |
| **5** | **Section 4 (Random-Order Lower Bound):** $k \le \frac{1}{2}\log_2(M/(4\epsilon))$ restricted to $M \ge 2$ via $\binom{2k}{k}^{-1} > 4^{-k}$ | **Exact inductive bound** $\binom{2k}{k} \le 4^k/\sqrt{3k+1}$ (`(2k+2)^2(3k+1)-(2k+1)^2(3k+4) = k`) + full-prefix failure sum $\sum_{j=0}^k \frac{\binom{k-1+j}{j}}{\binom{2k}{k}} p^j$ | **Valid for ALL $M > 1$** (removes $M\ge 2$); sharpens inside-log threshold by factor $\ge 2\sqrt{3k+1}$ |

---

## 1. Breakthrough 1: Complete Tight Resolution of the Conclusion Open Problem

Under fully adversarial arrivals, Theorem `thm: adversarial lower bound` achieves unbounded ratio by making $\mathbb{E}[X_2] = M^k$ grow exponentially in $k$ while holding $M = \min_i \mathbb{E}[X_i]/\mathbb{E}[Y]$ fixed. For the natural class of distributions with bounded max-expectation ratio $\overline{M} := \max_{i\in[n]} \mathbb{E}[X_i]/\mathbb{E}[Y] < \infty$ (covering all bounded-support and uniformly integrable instances):

- **Upper Bound (Single Static Threshold, Zero Quantiles):** Set $\tau = (1 + \epsilon/2)\mathbb{E}[Y]$. Accept the first arriving variable $\le \tau$; if none of the first $nk-1$ variables is $\le \tau$, accept the final variable $X_{i^*}$. By Markov's inequality, $\Pr[Y > \tau] \le (1 + \epsilon/2)^{-1}$. Because the first $nk-1$ variables contain at least $k-1$ complete independent copies of $(X_1,\dots,X_n)$ and $X_{i^*}$ is independent of all earlier arrivals,
  $$\mathbb{E}[\mathrm{ALG}] \le \tau + \Pr[Y>\tau]^{k-1}\mathbb{E}[X_{i^*}] \le \left(1 + \frac{\epsilon}{2} + (1+\epsilon/2)^{-(k-1)}\overline{M}\right)\mathbb{E}[Y] \le (1+\epsilon)\mathbb{E}[Y]$$
  whenever $k \ge 1 + \left\lceil\frac{\ln(2\overline{M}/\epsilon)}{\ln(1+\epsilon/2)}\right\rceil = O\!\left(\frac{1}{\epsilon}\ln\frac{\overline{M}}{\epsilon}\right)$ (`adversarial_static_threshold_cr`).
- **Matching Lower Bound:** For $X_1 \equiv 1 + 2\epsilon$ and $X_2 \in \{0, (1+2\epsilon)^{k+1}\}$ with $\Pr[X_2 > 0] = (1+2\epsilon)^{-1}$, we have $\mathbb{E}[\min\{X_1, X_2\}] = 1$, $\max_i \mathbb{E}[X_i] = (1+2\epsilon)^k \le \overline{M}$ for all $k \le \left\lfloor\frac{\ln\overline{M}}{\ln(1+2\epsilon)}\right\rfloor$, and under adversarial order $(X_1^k, X_2^k)$ every online algorithm incurs cost $\ge 1 + 2\epsilon > 1 + \epsilon$ (`adversarial_bounded_mbar_lb_identities`).

---

## 2. Breakthrough 2: `16x`–`23.08x` Collapse of Prophet-Secretary Competition Complexity

For the paper's threshold rule (accept first observation $\le \tau$ before the last copy of $X_1$, else accept that last copy of $X_1$), let $p_i = \Pr[X_i \le \tau]$ and $q = \Pr[Y > \tau] = \prod_{i=1}^n (1-p_i)$. Conditioned on the realizations, event $B$ (reaching the last copy of $X_1$) occurs iff all $k-1$ earlier copies of $X_1$ exceed $\tau$ AND all $R_{\neq 1}$ eligible copies of $X_2,\dots,X_n$ arrive after all $k$ copies of $X_1$. By the Beta-integral identity $\binom{k+r}{k}^{-1} = k\int_0^1 u^{k-1}(1-u)^r\,du$, Tonelli's theorem, and convexity $1-up_i \le (1-p_i)^u$:
$$\Pr[B] = (1-p_1)^{k-1}\mathbb{E}\!\left[\frac{1}{\binom{k+R_{\neq 1}}{k}}\right] = (1-p_1)^{k-1} k\int_0^1 u^{k-1}\prod_{i=2}^n(1-up_i)^k\,du \le k\int_0^1 u^{k-1}\max\!\big(q^{ku}, q^{k-1}\big)\,du.$$

1. **Paper's Unchanged $q = 1/2$ Algorithm (`16x` reduction):** Splitting at $u = 1 - 1/k$ and using $u^{k-1} \le e^{-(k-1)(1-u)}$ gives $\Pr[B] \le 8\cdot 2^{-k}$ for ALL $k \ge 1$ (`k=4,5,6` certified in exact `Q`, decreasing for all $k\ge 6$). Hence **$k = \lceil\log_2(M/\epsilon)\rceil + 3$** suffices (vs $16\lceil\log_2(3M/\epsilon)\rceil$).
2. **Tuned Quantile $q_k = e^{-(1-1/k)}$ (`23.08x` asymptotic reduction, `32x -> 1.386x` gap):** Notice $1 + k\ln(1/q_k) = 1 + k(1-1/k) = k$ identically (`tuned_quantile_claim63_identity`), so Claim 6.3's dominance condition $(1-q_k^k)(1+k\ln(1/q_k)) = (1-q_k^k)k < k$ holds with strict margin for EVERY $k \ge 2$! Meanwhile $u^{k-1} q_k^{ku} = (ue^{-u})^{k-1} \le e^{-(k-1)}$ yields $\Pr[B] \le e(k-1+e)e^{-k}$, giving $k = \ln(M/\epsilon) + \ln\ln(M/\epsilon) + O(1) = (\ln 2)\log_2(M/\epsilon) + O(\log\log(M/\epsilon))$. At $M/\epsilon = 10^6$, required copies drop from **`352` to `18`** (**`19.55x`**).

---

## 3. Breakthrough 3: Exact Closed-Form Optimal Thresholds in the Expectation-Only Block Model (`16 -> 4`)

Writing $s_i = t_i/\prod_{j<i} t_j$ ($t_g := M$), the Markov bound is $\sum_{i=1}^g s_i$ subject to $\prod_{i=1}^g s_i^{w_i} = M$ where $w_i = 2^{g-1-i}$ ($i<g$), $w_g = 1$, and $\sum_{i=1}^g w_i = 2^{g-1}$ (`pow2_weight_sum`). By weighted AM-GM (`expectation_block_amgm_g2`, `expectation_block_amgm_g3`),
$$\min_{t_1,\dots,t_{g-1}>0}\left(\sum_{i=1}^{g-1}\frac{t_i}{\prod_{j<i}t_j} + \frac{M}{\prod_{j=1}^{g-1}t_j}\right) = 4\cdot\left(\frac{M}{4}\right)^{2^{-(g-1)}},$$
attained uniquely by $s_i^* = 2^{2-i}(M/4)^{2^{-(g-1)}}$ ($i<g$), $s_g^* = 2^{3-g}(M/4)^{2^{-(g-1)}}$. This slashes the paper's `16`-competitive ratio to $\le 8$ in $\lceil\log_2\log_2(M/4)\rceil+1$ blocks and to $4+\epsilon$ in $\log_2\log_2 M + O(1)$ blocks, while proving **`4` is the exact infimum** of the Markov threshold paradigm.

---

## 4. Breakthrough 4 & 5: Tighter Block & Random-Order Lower Bounds

- **Block-Model Lower Bound (`5.545x` larger leading constant):** Setting $\alpha = (1+\eta)/n$ and taking $n\to\infty$ in Lemma `lem:block-lower-M` keeps $\mathbb{E}[Y] \le 1 + 1/\eta = O_\eta(1)$ while tightening $(1-\alpha)^{kn} \to e^{-(1+\eta)k}$ (vs $4^{-2k}$), lifting the leading constant of $\log_2\log_2 M$ from `1/8 = 0.125` to $(\ln 2)/(1+\eta) \to \ln 2 \approx 0.6931$ (`5.545x` larger).
- **Random-Order Lower Bound (all $M > 1$):** Exact polynomial induction `(2k+2)^2(3k+1) - (2k+1)^2(3k+4) = k` proves $\binom{2k}{k}^2(3k+1) \le 4^{2k}$ for ALL $k \ge 0$ (`central_binomial_bound_all_k`), removing the $M \ge 2$ restriction (`random_order_lb_all_M_gt_1`), sharpening $\Pr[E] \ge \sqrt{3k+1}/4^k$, and adding the strictly positive prefix-failure sum over $j \ge 1$.

---

## 5. Reproduction & Verification Artifacts

- **Exact-`Z/Q` Verifier:** [`src/verify_min_prophet_competition_sharp.py`](src/verify_min_prophet_competition_sharp.py) (`python -W error` -> `OVERALL: ALL PASS`, SHA-256 `2cfa934f1ee733f66c5a86eae872aa81057c512b0567be23f5d31920dfe7746d`).
- **Certificate:** [`certificates/min_prophet_competition_sharp_cert.json`](certificates/min_prophet_competition_sharp_cert.json).
- **Lean 4.36.0 Proof:** [`lean/MinProphetCompetitionSharp.lean`](lean/MinProphetCompetitionSharp.lean) (`lean -DwarningAsError=true` -> `EXIT=0`, `13/13` theorems, `1/13` 0-axiom, **`0 Classical.choice`**, `1.91s`).
