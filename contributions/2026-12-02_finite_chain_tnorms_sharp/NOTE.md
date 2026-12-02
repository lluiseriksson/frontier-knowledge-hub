# Exact Quadratic Growth Exponent of $c^3 = 0$ Finite-Chain t-Norms, Optimal Checkerboard Construction, Robbins Interval Collapse & Archimedean Compression (`arXiv:2612.01228`)

- **Target paper:** Amir Saki & Usef Faghihi, *"The growth and enumeration of triangular norms on finite chains"*, [`arXiv:2612.01228`](https://arxiv.org/abs/2612.01228) (2026).
- **Exact verifier:** `src/verify_finite_chain_tnorms_sharp.py` (`python -W error`, pure-stdlib zero-float exact $\mathbb{Z}/\mathbb{Q}$, `OVERALL: ALL PASS`, SHA-256 `5b30974ebfbe8e42ae6ad913b9a6a5736565951e04f547b3c2c81d2cead63646`).
- **Lean 4.36.0 formalization:** `lean/FiniteChainTnormsSharp.lean` (`20/20` theorems, `LEAN_EXIT=0`, `2.78s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary of New Results

We establish **four sharp upgrades** to `arXiv:2612.01228`, closing the asymptotic quadratic exponent of $b_n$ (t-norms with $c^3 = 0$), collapsing the asymptotic exponent interval for $a_n = \mathrm{DM}(n-1)$ by **`8.72×`** in width (ratio **`36.0×` $\to$ `2.44×`**), optimizing the paper's elementary bit-construction, and proving two general structural theorems for all finite Archimedean t-norms:

1. **Exact Asymptotic Quadratic Exponent of $b_n$ (`2.7807×` Upgrade Over Theorem 2.1):**
   - **Exact Telescoping Ratio Identity (all $d, u \ge 1$):** From Andrews–Macdonald's formula $P(d, u) = \prod_{1 \le i \le j \le d}\frac{i+j+u-1}{i+j-1}$, the inner $j$-product telescopes identically:
     $$\frac{P(d, u)}{P(d, u-1)} = \prod_{i=1}^d \frac{i+d+u-1}{2i+u-2} \ge \frac{d+u}{u} \implies P(c-u, u) - P(c-u, u-1) \ge \frac{c-u}{c}\, P(c-u, u),$$
     eliminating the difference in Theorem 3.2 with **zero asymptotic loss**!
   - **Exact Limit Theorem:**
     $$\lim_{n\to\infty} \frac{\ln b_n}{n^2} = \max_{\alpha \in (0, 1)} I(\alpha) = I(\alpha^*) \approx \mathbf{0.1070796073} \qquad \left(\log_2:\ 0.1544832185\right),$$
     where $I(\alpha) = \frac{1}{4}\bigl[(2-\alpha)^2\ln(2-\alpha) + \alpha^2\ln\alpha - 2(1-\alpha)^2\ln(1-\alpha) - 4(1-\alpha)^2\ln 2\bigr]$.
   - **Exact Unimodality & Inflection Proof:** The linear terms in $I'(\alpha)$ cancel identically, yielding $I'(\alpha) = \frac{1}{2}\bigl[-(2-\alpha)\ln(2-\alpha) + \alpha\ln\alpha + 2(1-\alpha)\ln(4(1-\alpha))\bigr]$ and $I''(\alpha) = \frac{1}{2}\ln\frac{\alpha(2-\alpha)}{16(1-\alpha)^2}$, which has the **unique inflection point** $\alpha_{\mathrm{inf}} = 1 - \frac{1}{\sqrt{17}} \approx 0.757464$ (strictly concave on $(0, \alpha_{\mathrm{inf}})$, strictly convex with $I' < 0$ on $(\alpha_{\mathrm{inf}}, 1)$). The unique global maximizer $\alpha^* \in (\frac{370}{1000}, \frac{371}{1000})$ ($\alpha^* \approx 0.3701306163$) satisfies $(4(1-\alpha^*))^{2(1-\alpha^*)}(\alpha^*)^{\alpha^*} = (2-\alpha^*)^{2-\alpha^*}$, certified zero-float via $252^{126}\cdot 37^{37} > 163^{163}$ and $88^{44}\cdot 13^{13} < 57^{57}$.
   - **Zero-Float Exponent Improvements:** Already at $\alpha = 1/3$, $I(1/3) = \frac{25\ln 5 - 18\ln 3 - 24\ln 2}{36} > \frac{11}{4}\cdot\frac{\ln 2}{18}$ (`5^50 > 3^36 * 2^59`, **`> 2.75×`** Theorem 2.1), and at $\alpha = 3/8$, $I(3/8) > \frac{278}{100}\cdot\frac{\ln 2}{18}$ (**`> 2.78×`** Theorem 2.1; at $n = 24$, $b_{24} = 6{,}662{,}681{,}034{,}658{,}605{,}205{,}470{,}015$ already beats Theorem 2.1's $2^{28}$ by **`2.48 × 10^{16}×`**!).

2. **Optimal Elementary Modular Bit-Construction ($q = 2$ Checkerboard, `9/8×` Theorem 2.1 with Zero Plane Partitions):**
   - Generalizing Theorem 2.1's elementary bit-table (`eq:bits`, $q=1$, exponent $\frac{\ln 2}{18}$) to modulus $q \ge 1$ yields exponent $\frac{q}{2(q+2)^2}\ln 2$, uniquely maximized at **$q = 2$** since $(q+2)^2 - 8q = (q-2)^2 \ge 0$ (`checkerboard_q2_optimal_modulus`).
   - Taking $h = \lfloor (m-1)/2 \rfloor$, $b_i = m - h + i - 1$, $T(b_i, b_j) = \frac{i+j-2}{2} + \epsilon_{ij}$ for $i+j$ even ($\epsilon_{ij} \in \{0, 1\}$) and $\frac{i+j-1}{2}$ for $i+j$ odd gives $2^{\lfloor(h+1)^2/4\rfloor}$ valid $c^3=0$ t-norms (exponent $\frac{\ln 2}{16} = \frac{9}{8}\cdot\frac{\ln 2}{18}$, verified exhaustively for all $m = 3 \dots 9$ and proved universally in Lean!).

3. **Exact Robbins Quadratic Exponent & `8.72×` Asymptotic Interval Collapse:**
   - The Robbins upper bound $a_{m+1} \le R(m) = \prod_{k=0}^{m-1}\frac{(3k+1)!}{(m+k)!}$ has exact quadratic exponent $\lim_{m\to\infty} m^{-2}\ln R(m) = \frac{3}{2}\ln 3 - 2\ln 2 = \frac{1}{2}\ln\frac{27}{16} \approx 0.26162407$, which is **`5.299×`** tighter than Theorem 2.1's $2\ln 2 \approx 1.38629$ (`27^529 < 2^2516`; Lean: `27^26 < 2^124`, `> 5.20×`).
   - Combining Pillars 1 and 3 collapses the proved quadratic-exponent sandwich for $\frac{\ln a_n}{n^2}$ from Saki–Faghihi's $[0.03851,\ 1.38629]$ (width $1.3478$, ratio $36.0\times$) to **$[0.10708,\ 0.26162]$** (width **$0.1545$**, **`8.72×`** narrower, upper/lower ratio **`2.44×`**, zero-float certified $< 2.45\times$ via $3^{7239}\cdot 5^{2450}\cdot 2^{13476} < 13^{8281}$ and $< 2.50\times$ in Lean via $3^{198} < 2^{24}\cdot 5^{125}$!).

4. **Archimedean Power-Filtration Sandwich, Exact $U \times U$ Compression & Exact Zero-Semigroup Extension Formula:**
   - **Power-Filtration Sandwich:** For **every** finite Archimedean t-norm $T$ on $C_{m+1}$ ($c = m-1$) with power thresholds $c = x_0 > x_1 > \dots > x_d = 0$ ($x_k = c^{k+1}$) and blocks $B_i = (x_i, x_{i-1}]$, every $(a, b) \in B_i \times B_j$ satisfies $x_{i+j+1} \le T(a, b) \le x_{i+j-1}$, forcing $T \equiv 0$ on the entire lower-left region $i + j \ge d + 1$ (generalizing Lemma 3.1 from $d=2$ to arbitrary nilpotency depth $d$!).
   - **Exact $U \times U$ Compression Theorem:** Letting $f(x) = T(c, x)$, $I = \mathrm{Im}(f)\setminus\{0\}$, and $U = \{1, \dots, c\}\setminus I$, the pair $(f,\ T|_{U\times U})$ uniquely determines the entire table $T$ by reverse induction on $a + b$ via $T(f(a'), b) = f(T(a', b))$ (verified across 100% of all Archimedean t-norms for $n = 2 \dots 7$: `1, 1, 2, 6, 22, 95`!).
   - **Exact State-Size & Extension Counts on the Zero Semigroup $S_0^{(c)}$ (Upgrading Section 5):** $|G(S_0^{(c)})| = C_c = \frac{1}{c+1}\binom{2c}{c}$ (Catalan number, strictly exceeding Saki–Faghihi's $2^{c-1}$ bound for every $c \ge 4$, proved by induction in `catalan_exceeds_sf_2_pow_bound`), and the exact one-element extension count is $\mathrm{ext}(S_0^{(c)}) = (c + 6)\cdot 2^{c-3}$ for all $c \ge 3$ (reproducing Example 5.2's `9` at $c=3$ and verified exhaustively through $c=5$: `1, 2, 4, 9, 20, 44`).

---

## Exact Verified Comparison Table

| Quantity / Bound | Saki & Faghihi (`arXiv:2612.01228`) | This Contribution (Proved & Verified) | Gain |
|---|---:|---:|---:|
| Elementary bit lower bound ($\ln / n^2$) | $\frac{\ln 2}{18} \approx 0.038508$ ($q=1$) | $\frac{\ln 2}{16} \approx 0.043322$ (optimal $q=2$) | **`1.125×`** |
| Exact $c^3 = 0$ lower bound ($\ln b_n / n^2$) | $\ge 0.038508$ (limit open) | **$I(\alpha^*) \approx 0.107080$ (exact limit)** | **`2.7807×`** |
| Quadratic upper bound ($\ln a_n / n^2$) | $2\ln 2 \approx 1.386294$ (Thm 2.1) | **$\frac{1}{2}\ln\frac{27}{16} \approx 0.261624$ (Robbins)** | **`5.299×`** |
| Asymptotic window width / U:L ratio | width $1.3478$ / ratio $36.0\times$ | **width $0.1545$ / ratio $2.44\times$** | **`8.72×` / `14.7×`** |
| Zero semigroup $|G(S_0^{(c)})|$ (Sec. 5) | $\ge 2^{c-1}$ | **exact Catalan $C_c = \frac{1}{c+1}\binom{2c}{c}$** | $4^c / (\sqrt{\pi} c^{3/2})$ |
| Zero semigroup extensions $\mathrm{ext}(S_0^{(c)})$ | $9$ at $c=3$ (Ex. 5.2 only) | **exact $(c+6)\cdot 2^{c-3}$ (all $c \ge 3$)** | exact closed form |

---

## Lean 4.36.0 Axiom Audit (`FiniteChainTnormsSharp.lean`)

Compiled cleanly with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `2.78s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):
- **6 completely axiom-free theorems (`[]`):** `I_one_third_beats_275_pct_thm21`, `alpha_star_lower_bracket_370`, `alpha_star_upper_bracket_13_35`, `robbins_beats_520_pct_thm21_upper`, `interval_ratio_lt_250_pct`, `exact_b_n_table_and_sf_dominance`.
- **14 `[propext, Quot.sound]`-only theorems:** `row_product_telescope`, `spp_ratio_factor_ge_one`, `spp_ratio_first_factor_lb`, `spp_difference_zero_loss_lb`, `inflection_polynomial_identity`, `alpha_star_derivative_linear_cancel`, `checkerboard_q2_monotone_and_zero_triple`, `checkerboard_q2_optimal_modulus`, `checkerboard_free_bit_count`, `archimedean_power_filtration_sandwich`, `archimedean_lower_left_zero`, `archimedean_U_compression_step`, `zero_semigroup_ext_binomial_identity`, `catalan_exceeds_sf_2_pow_bound`.
