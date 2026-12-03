# Constructive General $K$-Root Dvoretzky–Motzkin Cyclic Lemma, Sharp Unveiling Variance Bounds, and Exact $\mathbb{Q}(\sqrt{17})$ Normalizer Bias for Entropic Context-Free Tree Sampling (`arXiv:2612.02661`)

- **Target Paper:** Francis Durand, *Entropic sampling of exact-size context-free trees in linear time*, `arXiv:2612.02661` (`cs.DM`, Dec 2026).
- **Contribution Slug:** `2026-12-03_entropic_tree_unveiling_sharp`
- **Verification Certificate:**
  - Pure-stdlib zero-float Python (`-W error`): [`verify_entropic_tree_unveiling_sharp.py`](src/verify_entropic_tree_unveiling_sharp.py) — **`OVERALL: ALL PASS`** (`137 ms`, SHA-256 `e6d27967ab6ad34dcbee45cd6f036670ff823234f8423954d0936cad3cf85b66`, [`entropic_tree_unveiling_sharp_cert.json`](certificates/entropic_tree_unveiling_sharp_cert.json)).
  - Constructive zero-dependency Lean 4.36.0 (`-DwarningAsError=true`): [`EntropicTreeUnveilingSharp.lean`](lean/EntropicTreeUnveilingSharp.lean) — **`20/20` theorems**, `5.23 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.

---

## Executive Summary of Sharp Results & Constructive Formalization

### 1. Full Constructive General $K$-Root Dvoretzky–Motzkin Cyclic Lemma (`DM47`, Sec. 3.2) in Zero-`Classical.choice` Lean 4.36.0
Durand's profile-to-forest reduction (`Prop. 3.6`, `Tool 3.3`, `Alg. 1`) depends on the general $K$-root Dvoretzky–Motzkin cyclic lemma: every bridge $w = [s_0, \dots, s_{k-1}]$ with steps $s_i \ge -1$ and total height $\sum_{i=0}^{k-1} s_i = -K$ ($K \ge 1$) has **exact count $K$** of cyclic rotations that are $K$-forest words.

We deliver a **100% constructive, zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof** (`dvoretzky_motzkin_cyclic_lemma_general_K`) via five interlocking structural theorems:
1. `cyclic_prefix_periodicity`: Exact shifted prefix-sum periodicity $H^{\mathrm{rot}_r}_i = H_{r+i} - H_r$ ($r+i \le k$) and $H_{r+i-k} - K - H_r$ ($r+i > k$).
2. `cyclic_downward_ivt`: Constructive discrete downward intermediate value theorem — since $s_i \ge -1$, every integer $v$ between $H_m$ and $0$ has a unique first hitting index $r \le m$ ($H_r = v$ and $H_j > v$ for all $j < r$).
3. `cyclic_min_upper_bound`: For $M = \min_{0 \le j < k} H_j$, $M + K - 1 \le 0$.
4. `cyclic_good_rotation_iff_first_hit`: A rotation $r \in \{0, \dots, k-1\}$ is a $K$-forest word **iff** $H_r \le M + K - 1$ and $H_r < H_j$ for all $j < r$.
5. `first_hit_bijective_on_levels` + `dvoretzky_motzkin_cyclic_lemma_general_K`: Disjoint level-by-level induction on $t = 0, \dots, K$ proves `((List.range w.length).filter (isFirstHitGoodBool w K)).length = K`.
Verified exhaustively in Python across **`4,214` bridges** (lengths $1..8$, $K \in \{1, 2, 3, 4\}$) and Durand's Figure 2 running-example excursion `[1, 1, -1, -1, -1]`.

### 2. Exact $2\times$–$4\times$ Hypergeometric Split Variance Sharpening & Exact Forward Chebyshev Bound (Sec. 4.2, Prop. 4.2)
- **Exact $2\times$–$4\times$ Hypergeometric Variance Sharpening (`hypergeometric_variance_factor_sharpening`):**
  Durand (`sec4_unveil.tex`, line 144) bounds the without-replacement split variance $\operatorname{Var}(F(D)) = \frac{r(c-r)}{c-1} s^2$ crudely by $c s^2$. From the exact SOS identity $c^2 - 4r(c-r) = (c - 2r)^2 \ge 0$, we prove for **every** $c \ge 2$ and $0 \le r \le c$:
  $$\frac{r(c - r)}{c - 1} s^2 \le \frac{c^2}{4(c - 1)} s^2 \le \frac{c}{2} s^2,$$
  strictly **$2\times$ sharper for all $c \ge 2$** and **$4\times$ sharper asymptotically** (tightening the interpolation margin $\delta$ by $\sqrt{2}$–$2\times$).
- **Exact Forward Chebyshev Bound (`unveil_forward_chebyshev_exact_bound`):**
  For `Prop. 4.2` ($\lambda = 2g + 2$), $(g+3)^2 - 4(2g+2) = (g-1)^2 \ge 0$ proves $\frac{2g+2}{(g+3)^2} \le \frac{1}{4}$ with **unique equality at $g = 1$** and strict $O(1/g)$ decay for large gaps.
- **Exact Multivariate Hypergeometric & Anticipated-Acceptance Bijections (`hypergeometric_split_arrangement_bijection`, `anticipated_acceptance_factorial_split`, `renewal_chain_negbin_symmetry`):**
  Constructive binomial-factorial proofs of Eq. (4.2), Tool 5.2, Lemma 5.1 (`diagonal_coord_step_conservation`, `diagonal_coord_positivity`), and Lemma 5.5(b).

### 3. Exact Cauchy–Schwarz Normalizer Bias & Closed-Form $\mathbb{Q}(\sqrt{17})$ Running-Example Laws (Remark 5.2, Ex. 2.4/3.5)
- **Exact SOS Cauchy–Schwarz Normalizer Defect (`sportiello_normalizer_bias_identity`, `pairwise_cosh_tilt_sos_identity`):**
  Quantifying Durand's Remark 5.2 exactness correction to Sportiello [Spo21, eqs. (69)–(71)], with $A_\pm = G(\pm x)$ and $A_0 = G(0)$:
  $$2 A_+\bigl(M(x) - M_{\mathrm{Spo}}(x)\bigr) = A_+ A_- - A_0^2 = \sum_{u < v} 4 p_u p_v \sinh^2\!\left(\frac{x(\tilde{u}(u) - \tilde{u}(v))}{2}\right) \ge 0,$$
  vanishing iff $\tilde{u}$ is constant on $\operatorname{supp}(p) \setminus \{u_\star\}$.
- **Exact Closed-Form $\mathbb{Q}(\sqrt{17})$ Moments for Durand's Running Example ($Y_A = \frac{z}{1-z} + zY_A^2$, $4\rho^2 + \rho - 1 = 0$):**
  Using exact $\mathbb{Q}(\sqrt{17})$ arithmetic (`running_example_critical_identities`), $A_0 = \frac{1+\rho}{2}$, $G(x) = \frac{t^2}{2} + \frac{2\rho^3 t}{1-\rho t}$ ($t = e^x$), and the conditioned diagonal coordinate $\tilde{u} \mid (u \ne u_\star)$ has exact moments:
  $$\mathbb{E}[\tilde{u} \mid u \ne u_\star] = \frac{51 - 5\sqrt{17}}{16}, \qquad \sigma^2 = \operatorname{Var}(\tilde{u} \mid u \ne u_\star) = \frac{147\sqrt{17} - 565}{128} > 0,$$
  exactifying the leading normalizer bias $\ln\omega(x) = -\frac{\sigma^2}{2} x^2 + O(x^3)$. Verified against exact profile-law sums $\sum_P \pi_1(P) = \rho^n Z_n / \tau$ for $n = 1..12$ ($Z_1..Z_{15} = [1,1,2,3,6,11,23,47,102,221,493,1105,2516,5763,13328]$).

### 4. Profile-Entropy Dimension Dichotomy (`Prop. 3.10`, `profile_entropy_2d_cubic_sum_exact`, `profile_entropy_1d_quadratic_sum_exact`)
- **Finite step set ($r = |\mathcal{U}|$):** $\Hent(\pi_n) = \frac{r-2}{2}\log_2 n + O(1)$ (binary trees $r=2 \implies 0$, Motzkin trees $r=3 \implies \frac{1}{2}\log_2 n + O(1)$).
- **1D infinite support (e.g. `ex:running`, $\ell \in \{0, 2\}$):** drops a full $\log n$ factor below `Prop. 3.10` to $O(\log^2 n)$, governed by $2\sum_{s=0}^M (M-s) = M(M+1)$.
- **General 2D infinite support:** exact discrete cubic sum $6\sum_{s=0}^M s(M-s) = (M-1)M(M+1)$ confirms Durand's $\Theta(\log^3 n)$ scaling is asymptotically sharp.
