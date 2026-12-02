# Sharp Lasota–Yorke Lower Bounds and Exact Algebraic Markov Upper Bound for Two-Chain Shellsort (`arXiv:2611.40195`)

- **Target Paper:** Pang Wei, *"Shellsort on Random Interleavings of Sorted Chains: Optimal Divisibility Tables and Unrestricted Bounds"* (`arXiv:2611.40195`).
- **Sweep / Contribution / Opportunity:** Sweep #216 / Contribution #194 / `OPP-2026-12-02-240`.
- **Verification:** `python -W error contributions/2026-12-02_shellsort_two_chain_sharp/src/verify_shellsort_two_chain_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `8c057778b4b70e6ab1f515181c8d522262868eb5a5e109744220a40228bdd42b`) and `lean -DwarningAsError=true contributions/2026-12-02_shellsort_two_chain_sharp/lean/ShellsortTwoChainSharp.lean` (`14/14` theorems, `4/14` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3.74s`).

---

## Executive Summary

Pang Wei (`arXiv:2611.40195`, Theorem `thm:vr-two-variation`) proved that the unrestricted two-chain Shellsort leading constant $\gamma = \lim_{m \to \infty} U_{2,m}/(n\log m)$ equals the finite odd-block infimum
$$\gamma = \inf_{(B,H)} \frac{p + \mu(B,H)}{2\log B},$$
and established the enclosure
$$\frac{1}{4\log\tau} \approx 0.410254 \;\le\; \gamma \;\le\; \frac{1094}{387\log 387} \approx 0.474433 \qquad (\text{interval width } 0.064179),$$
leaving the true value and attainment open. We unconditionally **collapse this open uncertainty interval by `4.199×`** (closing **`76.18%`** of the gap), proving:
$$\mathbf{\frac{229}{500} = 0.458} \;\le\; \gamma \;\le\; \mathbf{\frac{13\sqrt{41}+9}{16\sqrt{41}\,\log\!\left(\frac{7+\sqrt{41}}{2}\right)} \approx 0.4732841831} \qquad (\text{new width } \le \mathbf{0.01528418}).$$

---

## Main Results

### 1. Exact Discrete–Continuous Equivalence & Infinite Algebraic Markov Upper Bound (`gamma <= 0.4732841831`)
- **Exact Transfer-Operator Identity:** For every odd block $(B; h_1, \dots, h_p = 1)$ with $h_0 = B$ and $q_i = h_{i-1}/h_i > 1$, every unit cell $(d - 1/2, d + 1/2)$ maps affinely under $\operatorname{rem}_{h_i}$ with constant quotient $\operatorname{round}(x/h_i) = \operatorname{round}(d/h_i)$. Hence $\mu(B, H)$ equals **identically** (zero asymptotic error) the continuous transfer-operator cost $\sum_{i=1}^p \mu(q_i, \rho_{i-1})$ where $\rho_0 = \mathbf{1}_{[-1/2, 1/2]}$ and $(\mathcal{T}_q \rho)(r) = \frac{1}{q}\sum_{k\in\mathbb{Z}} \tilde{\rho}((k+r)/q)$.
- **Exact $2\times 2$ Algebraic Markov Family:** Extending the paper's $B = 7$ ($p=1$) and $B = 47$ ($p=2$) via the linear recurrence
  $$h_{-1} = 0,\quad h_0 = 1,\quad h_1 = 7,\quad h_{k+2} = 7 h_{k+1} - 2 h_k \qquad (1, 7, 47, 315, 2111, 14147, \dots),$$
  every term is odd (`markov_recurrence_always_odd`), and the single integer breakpoint $c_k = (h_k - 2 h_{k-1} - 1)/2$ satisfies the exact self-mapping invariant $c_k = 2 h_{k-1} + c_{k-1}$ (`markov_breakpoint_self_mapping`). The two-piece density weights $(w_1^{(j)}, w_2^{(j)}) = (h_j, h_j - h_{j-1})$ evolve under the exact $2\times 2$ integer matrix $M = \begin{pmatrix} 5 & 2 \\ 4 & 2 \end{pmatrix}$ (`markov_matrix_eigenvector_recurrence`, `markov_mass_conservation`) with Perron–Frobenius eigenvalue $q_* = \frac{7+\sqrt{41}}{2}$.
- **Explicit 4-Step Record & Exact Limit:** Already at $p = 4$, $(2111; 315, 47, 7, 1)$ gives $S_4 = 6884$ and $\frac{7664}{2111\log 2111} \approx 0.47427122 < \frac{1094}{387\log 387}$ (proved purely in $\mathbb{Z}$ via the rational bridge $271/211$ in `block_2111_beats_387_bridge`). As $p \to \infty$, the exact stationary shift mean $\mu_* = \frac{5}{8} + \frac{9}{8\sqrt{41}}$ yields
  $$\gamma \;\le\; \frac{13\sqrt{41}+9}{16\sqrt{41}\,\log\!\left(\frac{7+\sqrt{41}}{2}\right)} \;\le\; 0.4732841831.$$

### 2. Lasota–Yorke Total-Variation Recursion & Peak-Density Lower Bound (`gamma >= 0.438`, Pure $M$-Bound Ablation)
- For every symmetric density $\rho_i = \mathcal{T}_{q_i}\rho_{i-1}$ on $[-1/2, 1/2]$ with total variation $V_i = \operatorname{Var}_{[-1/2,1/2]}(\rho_i)$ ($V_0 = 0$), integration yields $\|\rho_i\|_\infty \le M_i := 1 + V_i/2$ and the exact Lasota–Yorke recursion
  $$V_i \;\le\; \frac{V_{i-1} + 2\rho_{i-1}(1/2^-)}{q_i} \;\le\; \frac{2 + 2 V_{i-1}}{q_i} \quad\Longrightarrow\quad M_i \;\le\; 1 + \frac{2 M_{i-1} - 1}{q_i}.$$
- Setting $t_i = q_i / M_{i-1}$, each rounding bin has probability $\le 1/t_i$, so minimizing $\frac{1}{2}\sum |k| p_k$ subject to $0 \le p_k \le 1/t_i$ and applying the exact quadratic slack identity $4(K+1)(t - K - 1) - (t^2 - 1) = 1 - (t - (2K+2))^2 \ge 0$ (`mu_min_quadratic_slack_identity`) proves $\mu(q_i, \rho_{i-1}) \ge \mu_M(t_i) := \frac{t_i - t_i^{-1}}{8}\mathbf{1}_{t_i \ge 1}$.
- Using only this peak-density bound with the parameter-free potential $\Phi_0(V) = \log(1 + V/2) = \log M$ already proves unconditionally (certified in `19` 1D + `13,594` 2D exact rational boxes + analytic tails):
  $$\gamma \;\ge\; \frac{219}{500} = 0.438 \qquad (\text{vs. paper's } \frac{1}{4\log\tau} \approx 0.410254).$$

### 3. Sharp Integration-by-Parts + Lasota–Yorke Potential Bound (`gamma >= 229/500 = 0.458`)
- Writing $g_q(x) = \frac{1}{2}\lfloor q x + 1/2 \rfloor = \frac{q x}{2} + h(x)$ on $[0, 1/2]$, the $1/q$-periodic sawtooth satisfies $-\frac{1}{8q} \le 2\int_0^x h(u)\,du \le 0$ for all $x \ge 0$, which simultaneously gives $\frac{q - q^{-1}}{8} \le \mu_1(q) \le \frac{q}{8}$ and (`ibp_sawtooth_quadratic_bound`)
  $$\sup_{x \in [0, 1/2]} \left(-2\int_0^x \bigl(g_q(u) - \mu_1(q)\bigr)\,du\right) \;\le\; \frac{q}{32} + \frac{1}{8q}.$$
  Integration by parts then yields the sharp linear-in-$V$ sensitivity bound
  $$\mu(q, \rho) \;\ge\; \frac{q - q^{-1}}{8} - \frac{V}{2}\left(\frac{q}{32} + \frac{1}{8q}\right)$$
  (a **$4\times$ smaller** sensitivity to $V$ than the peak-density bound near $V = 0$).
- Combining both lower bounds with the strictly increasing nonnegative potential
  $$\Phi(V) = \frac{7}{5}\log\!\left(1 + \frac{3}{10} V\right) - \frac{V}{10 V + 3} \qquad (\Phi(0)=0,\; \Phi'(V) > 0\text{ via }\texttt{phi\_derivative\_strictly\_positive}),$$
  we prove $1 + \mu(q, \rho) + \Phi(V) - \Phi((2+2V)/q) \ge \frac{229}{250}\log q$ across **all** $(V, q) \in [0, \infty) \times (1, \infty)$ via:
  - **Region A ($V \ge 10,\; q \ge 1 + V/2$):** Cubic derivative positivity $H'(V) > 0$ for all $V \ge 2$ (`region_a_H_derivative_positive`) + `22` exact 1D rational intervals on $t \in [1, 15]$.
  - **Region B ($V \ge 10,\; 1 < q \le 1 + V/2$):** Unimodality in $q$ + exact endpoint ratio bounds (`region_b_unimodal_endpoint_bounds`) with positive rational margins at $q = 1, 2, 1 + V/2$.
  - **Region C ($0 \le V \le 10,\; t \ge 15$):** Monotonicity for $t \ge 15$ + `49` exact 1D intervals certifying $H(V) \ge -1/10$ on $[0, 10]$.
  - **Region D (compact box $V \in [0, 10],\; 1 \le q \le 15(1+V/2)$):** Certified with zero-float `Fraction` interval arithmetic in `15,934` 2D boxes (minimum margin $> 1.43 \times 10^{-7}$).
  Telescoping over $i = 1, \dots, p$ proves $\gamma \ge \frac{229}{500} = 0.458$ unconditionally.

### 4. Exact Zero-Float Classification of Composite & Small-$a$ Optimal Quotients (`thm:vr-least-prime`)
- Using exact `Fraction` binomial sums and rational `2 artanh` enclosures with exact tail cutoffs, we certify the unique optimal quotient $\mathcal{Q}_a$ for **every** $a \in [2, 105]$ (`0` ambiguities):
  - **Exact Composite Winners in $[2, 105]$:** Precisely the **11 odd values** $a \in \{5, 9, 11, 13, 15, 17, 21, 27, 33, 39, 45\}$, all with unique winner $q = 4$.
  - **Pure Rational Switch ($q = 4$ vs $q = 2$):** Since $\log 4 = 2\log 2$, $q = 2$ beats $q = 4$ iff $\psi(a, 4) - 2\psi(a, 2) > 1$; we prove this switch in-kernel in Lean 4 at $a = 45$ (`0.957376 < 1`) vs $a = 47$ (`1.001856 > 1`, `composite_q4_vs_q2_boundary_switch`, 0 axioms) and certify it for all odd $a \in [47, 105]$.
  - **Last $q = 3$ Exception in $[2, 105]$:** $a = 97$ (switches to $q = 2$ at $a = 101$).

---

## Reproducibility

```bash
python -W error contributions/2026-12-02_shellsort_two_chain_sharp/src/verify_shellsort_two_chain_sharp.py
lean -DwarningAsError=true contributions/2026-12-02_shellsort_two_chain_sharp/lean/ShellsortTwoChainSharp.lean
```
