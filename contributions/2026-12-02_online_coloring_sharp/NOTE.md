# Sharpening Online Coloring Lower-Bound Exponents, Clique-Seed Excess, and Sparse Selectors (`arXiv:2611.39505`)

- **Target paper:** Xin Li & Yaqiao Li, *"New stronger bounds for online coloring $k$-colorable graphs"* (`arXiv:2611.39505`, Dec 2026).
- **Hub reference:** Sweep #192, Contribution #179, `OPP-2026-12-02-216`.
- **Verification:** Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier [`src/verify_online_coloring_sharp.py`](src/verify_online_coloring_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `cca7d45c33f4f1cc9a2fc6555977e27ecc68bed4887eb44ba211b561df22a516`, [`certificates/online_coloring_sharp_cert.json`](certificates/online_coloring_sharp_cert.json)) + zero-dependency Lean 4.36.0 proof [`lean/OnlineColoringSharp.lean`](lean/OnlineColoringSharp.lean) (`12/12` theorems, `7/12` zero-axiom, `0 Classical.choice`, `0 sorry`, `0 warnings`, `1.94s`).

---

## Executive Summary

We establish four unconditional sharpenings of Li–Li (`arXiv:2611.39505`), tightening **every single explicit lower-bound exponent in Theorem 3** ($k = 3, 4, 5, 6, 7, 8$ and all $k \ge 9$), collapsing the large-$k$ constant from $41/4 = 10.25$ down to $27/4 = 6.75$ for all $k \ge 12$ ($31/4 = 7.75$ universally for all $k \ge 4$, and exact minimax limit $4 + o(1)$ asymptotically), accelerating the Lemma 5.4 clique seed by up to $5.0\times$, and pinpointing the exact $4.0\times$ / $64/11 \approx 5.818\times$ constant of Lemma 2.1's sparse-neighborhood selector:

| Result in `arXiv:2611.39505` | Paper Bound | Our Unconditional Sharpening | Gain / Impact |
|---|---|---|---|
| **Lemma 5.4 (`lem:seed`)** ($p \ge 1024$) | $z_p \le \frac{5\log_2 p}{p}$ ($p \ge 1024$) | $z_p \le \frac{7\log_2 p}{4p}$ ($\forall p \ge 2^{19}$), $\frac{\log_2 p + 2\log_2\log_2 p + O(1)}{p}$ asymp.; exact chain down to $p \ge 8$ | **$2.857\times$** ($\forall p \ge 2^{19}$), **$5.0\times$** asymp., **$128\times$** lower threshold, **$2.69\times$** at $1024$, **$3.18\times$** at $24310$ |
| **Theorem 3 large-$k$ ($\beta_k$)** | $\frac{k}{W_k} < \log_2 k + \frac{41}{4}$ ($10.25$) | $<\log_2 k + \frac{31}{4}$ ($\forall k \ge 4$), $<\log_2 k + \frac{29}{4}$ ($\forall k \ge 9$), $<\log_2 k + \frac{27}{4}$ ($\forall k \ge 12$), $\log_2 k + 4 + o(1)$ asymp. | **$-2.50$** ($\forall k \ge 4$), **$-3.50$** ($\forall k \ge 12$), **$-6.25$** asymptotic minimax collapse |
| **Theorem 3 small palettes ($b_3,\dots,b_8$)** | $\frac{18}{89}, \frac{5}{17}, \frac{7}{20}, \frac{154}{383}, \frac{17}{39}, \frac{6}{13}$ | **$\frac{35}{173}, \frac{43}{146}, \frac{53}{151}, \frac{56}{139}, \frac{38}{87}, \frac{61}{132}$** | **6/6** strictly beat both Theorem 3 rationals **and** paper's unrounded 4-decimal refs |
| **Lemma 2.1 (`lem:sparseselect`)** | $\frac{1}{16}\frac{\ln b}{b}$ core; $\frac{11}{1024}\frac{\ln(D/\sqrt\tau)}{D}$ total | **$\frac{1}{4}\frac{\ln b}{b}$ exact minimax core** (matching 2-point LB); **$\frac{1}{16}\frac{\ln(D/\sqrt\tau)}{D}$** total | **$4.0\times$** exact distribution-free core, **$64/11 = 5.818\times$** combined thinning boost |

---

## Theorem 1 — One-Step Clique-Seed Acceleration & Low-Threshold Exact Chain

In Lemma 5.4 (`lem:seed`), Li–Li force the doubling condition $p_1 \ge 4 d_1^2$ directly from step 0 using $d_0 = \lfloor p / (2\log_2 p + 4)\rfloor$ and $d_i = 2^i d_0$, which loses a factor of $2$ from requiring $2\log_2 p$ bits in step 0 and another factor of $2$ from $\sum_{i \ge 0} 2^{-i} = 2$, yielding $z_p \le 5\log_2(p)/p$ for $p \ge 1024$.

1. **One-Step Analytic Upgrade (Lemma 5.3 + Lemma 5.4):** For any $Q \ge 2^{19}$ ($L = \log_2 Q \ge 19$), apply Lemma 5.3 (`lem:coordinates`) once with $r_0 = \lceil L + 2\log_2 L + 3\rceil$ and $d_0 = \lfloor Q / r_0\rfloor$, yielding $p_1 = B(r_0) \ge 2^{r_0}/(r_0+1) \ge 4 Q L > 1024$ (using $r_0 + 1 \le 2L$ for all $L \ge 19$). Applying Lemma 5.4 directly to $p_1$ yields
   $$z_Q \le \frac{1}{\lfloor Q/r_0\rfloor} + \frac{5\log_2 p_1}{p_1} = \frac{\log_2 Q + 2\log_2\log_2 Q + O(1)}{Q},$$
   a **$5.0\times$ asymptotic sharpening**. Using the exact integer inequality $19^4 = 130{,}321 < 131{,}072 = 2^{17}$ ($\log_2 19 < 17/4$), exact rational arithmetic certifies
   $$z_Q \le \left(\frac{63/38}{1 - 63/2^{20}} + \frac{5}{4}\left(\frac{25}{1444} + \frac{1}{19}\right)\right)\frac{\log_2 Q}{Q} = \frac{10{,}570{,}662{,}841}{6{,}056{,}211{,}088}\frac{\log_2 Q}{Q} < \frac{7\log_2 Q}{4Q} \quad \forall\,Q \ge 2^{19}.$$
2. **Exact Finite 0/1/2-Step Chain ($p \ge 8$):** Any intermediate palette $p_m \ge 64$ with $d_m = \lfloor\sqrt{p_m}/2\rfloor \ge 2$ satisfies Lemma 5.4's doubling invariant $p_m \ge 4 d_m^2$ (giving $p_{m+j+1} \ge 2^{\sqrt{p_{m+j}}} \ge 4 d_{m+j+1}^2$ and tail excess $\le 2/d_m$, Lean theorem `clique_seed_doubling_tail_step`). Optimizing 0, 1, or 2 exact integer Lemma 5.3 steps extends Lemma 5.4 down to $p \ge 8$ ($128\times$ below $1024$), giving $W_{16} > 1.300$, $W_{64} > 4.377$, $W_{1024} = 20{,}950{,}240/380{,}089 > 55.119$ ($2.691\times$ over paper's $20.48$), and $W_{24310} = 109{,}372{,}315{,}455/106{,}073{,}012 > 1031.104$ ($3.181\times$ over paper's $324.13$).

---

## Theorem 2 — Universal & Asymptotic Collapse of the Large-$k$ Constant ($41/4 \to 27/4$ and $4 + o(1)$)

In Subsubsection `app:uniform-s1` (eq. `eq:large-fixed`), Li–Li bound $k/W_k < \log_2 k + 41/4$ for $k > K = B(17) = 24310$ by discarding the negative fractional part $\log_2 \theta \in (-1, 0]$ (where $\theta = 2^{\lfloor \log_2 k\rfloor}/k$), taking $Q = \lceil k^{3/2}\rceil$ (which costs $h/k \approx 1.414 k^{-1/4}$), and invoking the loose $5\log_2(Q)/Q$ seed.

Taking $r = \lfloor\log_2 k\rfloor$, $t = r + 3$, $Q = \lceil k^{4/3}\rceil \ge 2^{19}$, $h = \lceil\sqrt{2Q}\rceil + 1$, $d = \lfloor(k-h)/t\rfloor$, and $A = \lfloor 2^r / (d + r + 1)\rfloor$ for all $k \ge 24311$:

1. **Zero-Loss Reserve Inequality (`zero_loss_reserve_denominator`):** Since $h \ge \sqrt{2}k^{2/3} > (L+3)(L+1) \ge t(r+1)$ for all $k \ge 24311$ (verified at $k = 24311$ via $28969^3 < 24311 \cdot 10^9$ and $1414^2 < 2\cdot 1000^2$),
   $$d + r + 1 = \left\lfloor\frac{k - h}{t}\right\rfloor + (r + 1) \le \left\lfloor\frac{k}{t}\right\rfloor \le \frac{k}{t} \implies A > \theta t - 1$$
   with **zero $(r+1)/k$ penalty**.
2. **Sharp $Q$-Seed Term:** Since $d + 1 \le k/t$ and $\log_2 Q < \frac{4}{3}L + 1 < \frac{4}{3}t$, Theorem 1 yields $\frac{(d+1)z_Q}{2} < \frac{7}{6} k^{-1/3}$.
3. **Strict Convexity in $\theta \in [1/2, 1]$ & Exact Minimax Limit `4`:** Writing $e(L) = \frac{3}{2}2^{-L/3} + (L+3)2^{-L}$, $\delta_z(L) = \frac{7}{6}2^{-L/3}$, $M(L) = (1 - e)(1 - \delta_z)$, and $C(L) = \big[M(1 - \delta_z - (2-\delta_z)/(\theta t)_{\min})\big]^{-1}$, every $L$-coefficient is strictly decreasing for $L \ge 14.56$, and $\frac{\log_2\theta}{M} + \frac{C}{\theta}$ is strictly convex on $[1/2, 1]$ ($2CM\ln 2 > 1$), hence maximized at the endpoint $\theta = 1/2$:
   - **Asymptotic limit ($k \to \infty$, uniformly in $\theta$):** $M, C \to 1$, so
     $$\frac{k}{W_k} \le \log_2 k + \max_{\theta \in [1/2, 1]}\left(3 + \log_2\theta + \frac{1}{\theta}\right) + O\!\left(\frac{\log_2 k}{k^{1/3}}\right) = \log_2 k + 4 + O\!\left(\frac{\log_2 k}{k^{1/3}}\right),$$
     attaining $4$ at both endpoints $\theta \in \{1/2, 1\}$ (and $3.9139$ at $\theta = \ln 2$) — a **$6.25$-unit collapse** below $41/4$.
   - **Unconditional exact rational bound for all $k \ge 24311$:** At $k_0 = 24311$ ($14.56 < \log_2 k_0 < 14.57$, $k_0^{1/3} > 28969/1000$), exact rational evaluation gives $k/W_k - \log_2 k < 6.7023 < \mathbf{27/4}$ (`6.7278 < 27/4` even with the looser $(\theta t)_{\min} = (L_0+2)/2$).
   - **Unconditional universal bounds across all $k \ge 4$:** Combined with our zero-float integer-scaled bootstrapped table $T_k^*$ ($S = 10^6$) on $4 \le k \le 24310$ via $\ell_k = \lfloor \log_2(k^{64})\rfloor \le 64\log_2 k$, the exact integer margins $(4\ell_k + 64 c)T_k^* - 256 k S$ are strictly positive:
     - **$c = 27$ ($\frac{27}{4} = 6.75$) for ALL $k \ge 12$:** min margin $+133{,}009{,}208$ (at $k = 12$).
     - **$c = 29$ ($\frac{29}{4} = 7.25$) for ALL $k \ge 9$:** min margin $+25{,}499{,}904$ (at $k = 10$).
     - **$c = 31$ ($\frac{31}{4} = 7.75$) for ALL $k \ge 4$:** min margin $+18{,}249{,}728$ (at $k = 4$).

---

## Theorem 3 — Unconditional Tightening of All Six Small-Palette Exponents ($k = 3, \dots, 8$)

1. **Complete 244-Trace 3-Rank Family for $k = 4$ (`complete_k4_trace_count_469`):** In `four_hues()` (ranks $7, 8, 9$ of $I(2^{[4]})$), Li–Li restricted $(A, B)$ with $A \not\le B$ to `above_a == 2 or below_b == 2`, discarding **$135$ valid separated traces** with `above_a == 4` and `below_b == 4`. By poset transitivity ($A \le X \le B \Rightarrow A \le B$), the upper-neighbor set of $A$ and lower-neighbor set of $B$ in rank $8$ are always disjoint, leaving $24 - 4 - 4 = 16$ free middle ideals. Retaining all $244$ separated traces $\{16: 135,\, 18: 96,\, 20: 12,\, 24: 1\}$ at $t = 16$ boosts the outer alphabet exactly **$3.35\times$**:
   $$q_4 = 135\binom{0}{0} + 96\binom{2}{1} + 12\binom{4}{2} + 1\binom{8}{4} = 469 \qquad (\text{vs. } 140 \text{ at } t = 18).$$
2. **New 3-Rank $(1,1)+(0,0)$ Interval Family for $k = 8$ (`three_rank_k8_trace_count_2828`):** Replacing Li–Li's 2-rank $(0,2)$ family on $2^{[8]}$ ($q = \binom{56}{2} = 1540$ at $t = 60$) by all non-comparable $(A, B)$ pairs from ranks $3$ and $5$ (each leaving $70 - 5 - 5 = 60$ free rank-$4$ sets) plus the all-lower trace boosts the outer alphabet **$1.836\times$** at the **exact same $t = 60$**:
   $$q_8 = 56\cdot\left(56 - \binom{5}{2}\right) + \binom{10}{5} = 2576 + 252 = 2828 \qquad (\text{vs. } 1540).$$
3. **Full Fixed-Point Bootstrap ($T_3,\dots,T_8$ + Theorem 1 Seed):** Iterating the zero-float integer DP ($S = 10^6$, widths $w \in [3, 34]$) jointly with Theorem 1's finite seed chain ($p \ge 8$) and feeding $T_3,\dots,T_8$ back into $T_k^*$ strictly sharpens **every single small-palette exponent** above both Theorem 3's rationals and the paper's unrounded 4-decimal reference values (`small_palette_strict_upgrade_all_six`):

| $k$ | Paper Thm. 3 | Paper 4-Dec Ref | **New Certified Rational** | Exact Zero-Float $g_k$ |
|---:|---:|---:|---:|---:|
| $3$ | $18/89 \approx 0.202247$ | $0.2023$ | **$35/173 \approx 0.202312$** | `0.20234877...` |
| $4$ | $5/17 \approx 0.294118$ | $0.2944$ | **$43/146 \approx 0.294521$** | `0.29456661...` |
| $5$ | $7/20 = 0.350000$ | $0.3509$ | **$53/151 \approx 0.350993$** | `0.35099825...` |
| $6$ | $154/383 \approx 0.402089$ | $0.4028$ | **$56/139 \approx 0.402878$** | `0.40293301...` |
| $7$ | $17/39 \approx 0.435897$ | $0.4367$ | **$38/87 \approx 0.436782$** | `0.43687837...` |
| $8$ | $6/13 \approx 0.461538$ | $0.4619$ | **$61/132 \approx 0.462121$** | `0.46216300...` |

---

## Theorem 4 — Exact Minimax Constant ($4.0\times$ / $5.818\times$) for Lemma 2.1's Sparse Selector

In Lemma 2.1 (`lem:sparseselect`), the triangle-free Martinsson–Steiner weight process yields selection probability $\mathbb{E}[f(X)]$ for $f(x) = e^{-x}(1 - e^{-a e^x})$ with $X \ge 0$, $\mathbb{E}[X] \le ba$. Li–Li pick $a = (\ln b)/(4b)$ and obtain $\ge a/4 = \frac{1}{16}\frac{\ln b}{b}$.

1. **Exact $4.0\times$ Minimax Core (`sparse_selector_markov_optimum`, `sparse_selector_two_point_envelope`):** Since $f'(x) = -e^{-x}(1 - (1 + a e^x)e^{-a e^x}) < 0$, $f$ is strictly decreasing on $[0, \infty)$. Applying Markov at $M = \lambda ba$ ($\lambda > 1$) with $a = \frac{\ln(b / \ln^2 b)}{\lambda b}$ gives $\mathbb{E}[f(X)] \ge \frac{\lambda - 1}{\lambda^2}(1 - o(1))\frac{\ln b}{b}$, maximized at $\lambda = 2$ with $\mathbf{\frac{1}{4}\frac{\ln b}{b}}$ (**$4.0\times$** over $\frac{1}{16}$). Conversely, for any $a = \theta(\ln b)/b$ ($\theta \in (0,1)$), the two-point law $X \in \{0, x_0\}$ with $\Pr(X = x_0) = ba/x_0$ and $x_0 = \ln(1/a) + \ln\ln(1/a)$ satisfies $\mathbb{E}[f(X)] \le (\theta(1-\theta) + o(1))\frac{\ln b}{b} \le (\frac{1}{4} + o(1))\frac{\ln b}{b}$, proving **`1/4` is the exact distribution-free minimax constant**.
2. **Exact $64/11 = 5.818\times$ Combined Thinning Constant (`sparse_selector_combined_boost_64_11`):** In the thinning step ($z = \alpha/\sqrt\tau$, $b = \lceil\beta D z\rceil$), the marginal factor scales as $\frac{1 - \alpha^2 - 1/\beta}{\beta}$. Setting $\beta = 2$ and $\alpha \to 0^+$ slowly yields $1/4$ vs. Li–Li's $(\alpha = 1/4, \beta = 4) \mapsto 11/64$, combining with the $4.0\times$ core for an exact **$64/11 \approx 5.818\times$** constant improvement ($\frac{1}{16}\frac{\ln(D/\sqrt\tau)}{D}$ vs. $\frac{11}{1024}\frac{\ln(D/\sqrt\tau)}{D}$).

---

## Reproducibility

```powershell
python -W error contributions/2026-12-02_online_coloring_sharp/src/verify_online_coloring_sharp.py
lean -DwarningAsError=true contributions/2026-12-02_online_coloring_sharp/lean/OnlineColoringSharp.lean
```
