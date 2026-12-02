# Exact Global Prefix Duality, Small-$m$ Breakthrough, and $250\times$/$274{,}725\times$ Threshold Collapses for Randomized Online Scheduling (`arXiv:2611.38209`)

- **Target preprint:** Jianan Lin, *An Improved Lower Bound for Randomized Online Scheduling* (`arXiv:2611.38209`).
- **Context:** Lin's Theorem 2 broke the 32-year Chen–van Vliet–Woeginger (1994) / Sgall (1997) lower bound $\sigma_m = \frac{1}{1-(1-1/m)^m} \to \frac{e}{e-1}$ by proving $R_m^* \ge \frac{e}{e-1} + \frac{1}{715}$ for every $m \ge 10^8$, using a two-batch continuation $(J_r, J'_r)$ of sizes $(u_r, 2u_r)$ on $r \in [K]$ together with a flat block of $D$ equal-size jobs in the prefix. Lin's Section 5 explicitly highlighted improving the lower bound for small numbers of machines as a natural open next step.
- **Author / Verification:** Lluis Eriksson (`editor@airr.science`). All rational certificates are verified with zero floating-point arithmetic (`src/verify_online_scheduling_sharp.py`, AST `0/0/0`, `SHA256-16: cb91e061e65246b2`), and all 7 algebraic cores are formalized in Lean 4.36.0 (`lean/OnlineSchedulingSharp.lean`, `0 warnings`, `0 sorry`, `0 Classical.choice`, 2 axiom-free).

---

## 1. Exact Global Prefix Duality & Sharp $1/715$ Unit-Fraction Barrier

Consider Lin's continuum two-batch framework with removed stopping set $S = [0, x] \cup [\tfrac{1}{2}, \tfrac{1}{2}+x]$ ($0 < x < \tfrac{1}{2}$). Let $p:[0,1]\to\mathbb{R}_{\ge 0}$ be **any** integrable prefix profile (arbitrary shape, multiple flat blocks, or even non-monotone!) with cumulative mass $W(t) = s_0 + \int_0^t p(u)\,du$, $W(1) = 1$, and let $M(t) = \operatorname{OPT}(I_t)$ satisfy $M$ nondecreasing, $M(t) \ge W(t)$ and $M(t) \ge W'(t)$ on $[0, 1]\setminus S$, and $W(\tfrac{1}{2}+x) - W(\tfrac{1}{2}) \le x A$ where $A := M(\tfrac{1}{2}+x)$.

### Theorem 1 (Exact Global Prefix Duality & Unique Optimal Block)
For every $x \in (0, \tfrac{1}{2})$ with $y^*(x) := x e^{\frac{1}{2}-x} \le \tfrac{1}{2}$, define $\lambda := 1 - e^{-(\frac{1}{2}-x)} \in (0, 1)$, $t_1 := \tfrac{1}{2} + y^*(x)$, and the dual multipliers
$$g_1(t) := 1 - e^{-(t-x)} \text{ on } [x, \tfrac{1}{2}], \qquad g_2(t) := 1 - e^{-(\frac{1}{2}-x + t - t_1)} \text{ on } [t_1, 1].$$
Since $g_i \in [0, 1]$ and $g_i' = 1 - g_i \ge 0$, combining $M \ge g_i W' + (1-g_i) W = (g_i W)'$ on $[x, \tfrac{1}{2}]$ and $[t_1, 1]$ with $M \ge \lambda W' + (1-\lambda) A$ on $[\tfrac{1}{2}+x, t_1]$ yields
$$Q[p] := \int_{[0, 1]\setminus S} M(t)\,dt \;\ge\; 1 - e^{-(1 - x - y^*(x))} + \underbrace{\bigl[(1-\lambda)(y^*(x) - x) - \lambda x\bigr]}_{=\, y^*(x) e^{-(1/2-x)} - x \,=\, 0} A \;=\; 1 - e^{-(1 - x - y^*(x))}.$$
Equality holds uniquely for Lin's single-flat-block profile with exact optimal block length $y = y^*(x) = x e^{\frac{1}{2}-x}$, where Lin's two-term formula $Q(x, y) = 1 - x e^{-(1/2-y)} - (1-y)e^{-(1-y-x)}$ collapses identically to $1 - e^{-(1 - x - y^*(x))}$.

### Corollary 1 (1D Collapse & Sharp $1/715$ Unit-Fraction Optimality Barrier)
Maximizing over **all** prefix profiles $p$ reduces Lin's continuum bound exactly to the 1-variable function
$$\Phi_\infty^*(x) = \frac{1 - 4\ln(1 - 2x)}{1 - e^{-(1 - x - x e^{1/2-x})} - 3\ln(1 - 2x)} \qquad (y^*(x) \le \tfrac{1}{2}),$$
(and $y = \tfrac{1}{2}$ when $y^*(x) > \tfrac{1}{2}$). Certified pure-$\mathbb{Q}$ interval arithmetic across all of $(0, \tfrac{1}{2})$ (1,380 exact intervals) establishes:
$$1.583376664 \;<\; \Phi_\infty\!\left(\frac{38228}{10^6}, \frac{60663}{10^6}\right) \;\le\; \sup_{p,\,x} \Phi_\infty[p, x] \;<\; 1.5833772 \;<\; \frac{e}{e-1} + \frac{1}{714}.$$
Hence **no** modification of the prefix profile (multiple flat blocks, curved profiles, or non-monotone profiles) can reach $\frac{e}{e-1} + \frac{1}{714}$, and **$\frac{1}{715}$ is the sharpest possible unit fraction $\frac{1}{n}$** achievable within Lin's two-batch framework.

---

## 2. Exact Small-$m$ Breakthrough Against $\sigma_m$ (Resolving Lin's Section 5 Open Question)

Setting $(K, D) = (1, 2)$ in Lin's finite-$m$ bound $\Phi_m(K, D) = \frac{1 + 4H_m}{Q_m + 3H_m}$ yields $H_m = \frac{1}{h-1}$ ($h = \lfloor m/2 \rfloor$) and the exact algebraic identity (formalized in `small_m_cubic_gap_identity`):
$$(1 - q^m) - Q_m = \frac{1}{m} q^{m-h-2} + q^{m-3}\!\left(1 - \frac{2}{m} - \left(1 - \frac{1}{m}\right)^3\right) = \frac{1}{m} q^{m-h-2} + q^{m-3}\!\left(\frac{1}{m} - \frac{3}{m^2} + \frac{1}{m^3}\right).$$

### Theorem 2 (All Even $m \ge 4$ and All Odd $m \ge 31$ Beat $\sigma_m$)
With $(K, D) = (1, 2)$:
$$R_m^* \ge \Phi_m(1, 2) > \sigma_m = \frac{1}{1 - (1 - 1/m)^m} \qquad \text{for every even } m \ge 4 \text{ and every odd } m \ge 31.$$
- At $m = 4$: $R_4^* \ge \Phi_4(1, 2) = \frac{40}{27} \approx 1.48148 > \sigma_4 = \frac{256}{175} \approx 1.46286$ (exact rational gain $\frac{88}{4725} \approx +0.01862$).
- At $m = 6$: $R_6^* \ge \Phi_6(1, 2) = \frac{243}{160} = 1.51875 > \sigma_6 = \frac{46656}{31031} \approx 1.50353$.
- For odd $m \in \{5, 7, \dots, 29\}$, $\Phi_m(1, 2) < \sigma_m$ (exact transition at $m = 31$), while for all $m \ge 250$ our exact analytic lower bound certifies $m\bigl[(1-q^m)-Q_m + \frac{1-4q^m}{h-1}\bigr] > 0.01417 > 0$.

---

## 3. $274{,}725\times$ Collapse of the $\frac{e}{e-1}$ Threshold & $250\times$ Collapse of Lin's Theorem 2

Lin's Theorem 2 required $m \ge 10^8$ because his error bound $|\Phi_m - \Phi_\infty| < \frac{54}{m}$ did not exploit monotonicity or stationarity.

### Key Mechanism: Monotonicity + Stationary-Point Rounding Cancellation
1. Since $4 Q_m < 3$, $\Phi(H, Q) = \frac{1+4H}{Q+3H}$ is **strictly decreasing in both $H$ and $Q$** (`phi_monotone_in_H_and_Q`). Thus lower-bounding $\Phi_m$ requires only **one-sided upper bounds**:
   - Midpoint inequality on convex $1/t$: $H_m < \ln\frac{h - 1/2}{h - K - 1/2} \le H(x) + \frac{4x}{m(1 - 2x - 2/m)}$.
   - Exact one-sided exponential lower bound: $q^k \ge e^{-k/m}\bigl(1 - \frac{k}{2m(m-1)}\bigr)$.
2. Choosing the near-stationary rational pair $(x_0, y_0) = (\frac{38228}{10^6}, \frac{60663}{10^6})$ (where $|\nabla \Phi_\infty(x_0, y_0)| < 10^{-6}$ and $\Phi_\infty(x_0, y_0) - (\frac{e}{e-1} + \frac{1}{715}) > 1.355 \times 10^{-6}$) with nearest-integer rounding $K = \lfloor x_0 m + \frac{1}{2} \rfloor$, $D = \lfloor y_0 m + \frac{1}{2} \rfloor$ cancels the $O(1/m)$ rounding error completely, collapsing the finite-$m$ drift from Lin's $54/m$ to $\le 0.51/m$ ($>105\times$ tighter).

### Theorem 3 ($274{,}725\times$ Collapse of the $\frac{e}{e-1}$ Barrier)
$$R_m^* > \frac{e}{e-1} \qquad \text{for every even } m \ge 294 \text{ and every odd } m \ge 365 \quad (\text{hence every } m \ge 364).$$
(Certified by exact $\mathbb{Q}$ evaluation on all even $m \in [294, 500]$ and odd $m \in [365, 501]$ plus our one-sided analytic certificate for all $m \ge 500$; boundary values $m = 292$ and $m = 363$ are certified $< \frac{e}{e-1}$.)

### Theorem 4 ($250\times$ Collapse of Lin's Theorem 2)
$$R_m^* \ge \frac{e}{e-1} + \frac{1}{715} \qquad \text{for every } m \ge 400{,}000$$
(certified strictly in pure $\mathbb{Q}$ with residual $> 8.11 \times 10^{-8} > 0$, collapsing Lin's $m \ge 10^8$ by $250\times$).

---

## 4. Exact General-$\alpha$ and 3-Batch Impossibility Barriers

### Theorem 5 (Uniqueness of $\alpha = 2$ and 3-Batch $4/3$ Barrier)
1. **General integer batch ratio $(u, \alpha u)$ ($\alpha \ge 2$, $b = 1 - \frac{1}{\alpha}$):** The $x = 0$ derivative test $e^{-1} + e^{-(1-1/\alpha)} > \frac{\alpha}{\alpha-1}\bigl(\frac{\alpha+2}{e}-1\bigr)$ succeeds **exclusively at $\alpha = 2$** and fails strictly for every integer $\alpha \ge 3$.
2. **Weighted two-batch & three-batch $(u, 2u, 4u)$ barriers (`two_batch_weight_lambda1_optimal`, `three_batch_four_thirds_barrier`):** For any nonnegative weights $(w_0, w_1, w_2)$ on $(J_r, J'_r, J''_r)$, the identity
   $$2(w_0 + 3w_1 + 5w_2) + (2w_0 + 2w_1 + 6w_2) = 4(w_0 + 2w_1 + 4w_2)$$
   forces $3 \min(w_0+3w_1+5w_2,\; 2w_0+2w_1+6w_2) \le 4(w_0+2w_1+4w_2)$, capping the makespan-to-OPT ratio identically at $\frac{4}{3}$ (matching equal-weight two-batch $(1, 1)$).

---

## 5. Verification & Reproduction

```bash
python -W error contributions/2026-12-01_online-scheduling-prefix-duality-small-m-and-threshold-collapse/src/verify_online_scheduling_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_online-scheduling-prefix-duality-small-m-and-threshold-collapse/lean/OnlineSchedulingSharp.lean
```

- **Python verifier:** `AST_AUDIT: (0, 0, 0)`, runtime `~5.3s`, `SHA256-16: cb91e061e65246b2`, `OVERALL: ALL PASS`.
- **Lean 4.36.0:** `7/7` theorems, `0 warnings`, `0 sorry`, **`0 Classical.choice`**, 2 axiom-free (`[]`), compile time `1.20s`.
