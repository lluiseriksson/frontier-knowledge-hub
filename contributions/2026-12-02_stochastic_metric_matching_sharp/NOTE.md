# 61x–92x Constant Collapse for Stochastic Online Metric Matching (`arXiv:2611.40856`)

- **Target paper:** Chenglin Fan & Mingyu Kang (Seoul National University), *"Constant Competitive Ratios for Stochastic Online Metric Matching"* (`arXiv:2611.40856`, Dec 2026).
- **Hub reference:** Sweep #193, Contribution #180, `OPP-2026-12-02-217`.
- **Verification:** Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier [`src/verify_stochastic_metric_matching_sharp.py`](src/verify_stochastic_metric_matching_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `286745392274c7586a9e4113b76943fba31a18b3d1f180769d01fe1b46dfb8ab`, [`certificates/stochastic_metric_matching_sharp_cert.json`](certificates/stochastic_metric_matching_sharp_cert.json)) + zero-dependency Lean 4.36.0 proof [`lean/StochasticMetricMatchingSharp.lean`](lean/StochasticMetricMatchingSharp.lean) (`12/12` theorems, `6/12` zero-axiom, `0 Classical.choice`, `0 sorry`, `0 warnings`, `3.48s`).

---

## Executive Summary

Fan & Kang (`arXiv:2611.40856`) resolved the open question of Gupta–Guruganesh–Peng–Wajc (2019) by proving that Fair-Bias is $700$-competitive on canonical i.i.d. server distributions, yielding $1401$ (known i.i.d.), $4201$ (unknown i.i.d. finite metrics), $8403$ (unknown i.i.d. arbitrary metrics), and a single-match constant $C = 8C_1 \approx 43{,}163$ in Theorem A.1.

We establish a **61x–92x unconditional constant collapse across every main theorem of the paper** via an exponential-to-logarithmic sampling-integral identity ($B/\alpha \mapsto (1 + \ln B)/\alpha$), a halved greedy-packing radius bound, an elementary self-contained Khintchine random-walk bound, sharp cutoff-$1$ convex dominance, non-circular fixed-point closure, and optimal $\theta^* = 1/3$ Bernoulli-to-fixed-size conversion:

| Result in `arXiv:2611.40856` | Paper Bound | **Our Unconditional Sharpening** | Collapse Factor |
|---|---:|---:|---:|
| **Lemma 2.2** (`L(q)` linear radius bound) | $8qR$ ($q \le \lfloor n/2\rfloor$) | **$4(q - 1)R$** ($\forall\,1 \le q \le \lfloor n/2\rfloor + 1$) | **$2.0\times$** (+ exact $\lceil\cdot\rceil$ cancellation) |
| **Lemma 2.4** ($M_{1/3}$ density constant) | $114$ | **$83/10 = 8.3$** (fixed-pt $8.295$) | **$13.7\times$** |
| **Theorem 1.2 (Fair-Bias canonical CR)** | **$700$** ($684$ unrounded) | **$\le 11.429 < 23/2$ (integer $12$)** | **$61.2\times$** (`36.2x` on unchanged $M=114$!) |
| **Known i.i.d. finite metrics** ($1 + 2\alpha$) | **$1401$** | **$\le 23.86 < 24$** | **$58.4\times$** |
| **Theorem 1.1 (Unknown i.i.d. finite)** ($1 + 6\alpha$) | **$4201$** | **$\le 69.58 < 70$** | **$60.0\times$** |
| **Theorem 1.1 (Unknown i.i.d. arbitrary)** | **$8403$** | **$\le 140.15 < 141$** | **$59.6\times$** |
| **Lemma A.2** ($C_0$ in $L(q) \le C_0\sqrt{q}\,R$) | $512\sqrt{3} \approx 886.81$ | **$\le 161$** ($160.68$) | **$5.51\times$** |
| **Eq. (A.11)** ($C_1 = M_{1/2}$ in $H(t) \le C_1\sqrt{t}\,R$) | $\approx 5395.3$ | **$\le 637/10 = 63.7$** (fixed-pt $63.47$) | **$84.7\times$** |
| **Theorem A.1** ($g_k \le \frac{C}{n}\sqrt{\frac{n-k}{k}}\E[\OPT_\nu]$) | $8C_1 \approx 43{,}163$ | **$3\sqrt{6}\,C_1 \le 468.1 < 469$** | **$92.0\times$** |

---

## Theorem 1 — Exponential-to-Logarithmic Sampling Integral & Canonical CR $\le 11.43 < 12$

### 1.1 Capped Sampling Integral ($B/\alpha \to (1 + \ln B)/\alpha$)
By Section 2.1 of Fan–Kang, $h_0 = h_n = 0$ and $h_k \le \E[\OPT_\nu]$ for every $1 \le k \le n$. Since $H(t) = \sum_{k=0}^n \binom{n}{k}t^k(1-t)^{n-k}h_k$, we immediately have the uniform cap
$$H(t) \le \E[\OPT_\nu] \qquad \forall\, t \in [0, 1].$$
Whenever $H(t) \le M_\alpha t^\alpha R \le B t^\alpha \E[\OPT_\nu]$ with $B = 2 M_\alpha \ge 1$ (since $R \le 2\E[\OPT_\nu]$), splitting the exact identity $\E[\ALG] = \int_0^1 H(t)\,\frac{dt}{t}$ at $t_* = B^{-1/\alpha}$ yields
$$\frac{\E[\ALG]}{\E[\OPT_\nu]} \le \int_0^{B^{-1/\alpha}} B t^{\alpha - 1}\,dt + \int_{B^{-1/\alpha}}^1 \frac{dt}{t} = \frac{1 + \ln B}{\alpha}.$$
Even plugging in Fan–Kang's **unchanged** $M_{1/3} = 114$ ($B = 228$) collapses their $684$ ($700$) competitive ratio immediately to $3(1 + \ln 228) < \mathbf{19.289}$ (**$36.2\times$ collapse** in 3 lines!).

### 1.2 Four Structural Sharpenings Collapsing $M_{1/3}: 114 \to 83/10$
1. **Halved Lemma 2.2 (`halved_radii_packing_bound`):** Processing sites in nonincreasing order of $r_i = r_i(q)$ and retaining $i$ in $\mathcal{C}$ whenever $d(i, c) \ge (r_i + r_c)/2$ for all earlier $c \in \mathcal{C}$ assigns every other site $i$ to an earlier $c$ with $r_i \le r_c$ and $d(i, c) < (r_i + r_c)/2 \le r_c$. Every assigned site lies in the open ball of radius $r_c$ (size $\le q - 1$), giving $L(q) \le (q - 1)\sum_{c \in \mathcal{C}} r_c$. Taking $f_c(x) = \max\{r_c/2 - d(c, x), 0\}$ gives disjointly supported $1$-Lipschitz witnesses with $|\operatorname{supp}(f_c)| \le q - 1 \le \lfloor n/2\rfloor \le n/2$, so $f_c(c) - \nu(f_c) \ge r_c/4$ and
   $$L(q) \le 4(q - 1)R \qquad \forall\,1 \le q \le \lfloor n/2\rfloor + 1.$$
   Crucially, the factor $(q - 1)$ **exactly cancels** the $+1$ ceiling loss in $q = \lceil A u^{-2/3}\rceil$: $q - 1 < A u^{-2/3}$, giving $4uL(q) \le 16 A u^{1/3} R$ with zero rounding overhead.
2. **Self-Contained Random-Walk $L_1$ Bound (`random_walk_l1_ratio_strict_mono`, `random_walk_l1_base_bounds`):** For $T_m = \sum_{i=1}^m \varepsilon_i$, $a_k := \E[|T_{2k}|] = \frac{2k}{4^k}\binom{2k}{k}$ satisfies $\E[|T_{2k-1}|] = a_k$ and $(a_{k+1}/a_k)^2 = \frac{(2k+1)^2}{4k^2} > \frac{k+1}{k}$, so $a_k^2/(2k)$ is strictly increasing in $k \ge 1$. Since $a_2 = 3/2$ gives $a_2^2/4 = 9/16$, we obtain $\E[|T_m|] \ge \frac{3}{4}\sqrt{m}$ for all $m \ge 3$ (replacing Fan–Kang's $\sqrt{m/3}$ from 4th-moment Hölder, cutting $\sqrt{3} \approx 1.732 \to 4/3 \approx 1.333$).
3. **Sharp Cutoff-$1$ Convex Dominance (`convex_dominance_sharp_endpoints`):** For $qt \le \lambda$ (so $t|G| \le 2\lambda$) and every $\ell \ge 2$ with $\delta_\ell := (2\lambda)^\ell/\ell! < 1$, setting $c_\ell = (2\lambda)^{\ell - 1}/\ell!$, $u = c_\ell t$, and $\kappa_\ell = 1/(1 - \delta_\ell)$ satisfies $p = \Pr(K_G \ge \ell) \le (t|G|)^\ell/\ell! \le u|G|$, $p' = 1 - (1-u)^{|G|} \le u|G| \le \delta_\ell < 1$, hence $a = -\kappa_\ell u|G| \le -p$ and $b = \kappa_\ell \frac{u|G|}{p'}(1 - p') \ge \kappa_\ell(1 - \delta_\ell) = 1 \ge 1 - p$. This eliminates both factors of $2$ in Fan–Kang's tail and drops the truncation cutoff from $24$ down to **$M_0 = 1$** ($|\bar K_G - \bar K'_G| \le 1$, a **$24\times$ reduction** of the second term!).
4. **Non-Circular Fixed-Point Closure (`non_circular_fixed_point_closure`, `m13_main_branch_and_q_threshold`):** By symmetrization, $H(u) \le R$ for all $u \in (0, 1]$ (in fact $H(u) \le \max(u, 1-u)R$ via coupling with $J_i(1/2)$). Fixing $M^* = 83/10$, $A = 9/100 = (3/10)^2$, and $t_{\mathrm{cut}} = (M^*)^{-3}$ unconditionally:
   - For $u \ge t_{\mathrm{cut}}$: $H(u)/(u^{1/3} R) \le (t_{\mathrm{cut}})^{-1/3} = M^*$.
   - For $u < t_{\mathrm{cut}}$: $q = \lceil A u^{-2/3}\rceil \ge A(M^*)^2 > 6 \ge 4$ and $uq < A/M^* + (M^*)^{-3} =: \lambda^*$. Exact zero-float arithmetic certifies $\tau_{1/3} = \sum_{\ell \ge 2}\kappa_\ell c_\ell^{1/3} < 0.2907$, $c_{\mathrm{main}} = 16A + \frac{4}{3\sqrt{A}} = \frac{1324}{225}$, and $c_{\mathrm{main}}/(1 - \tau_{1/3}) < 8.295 < 83/10 = M^*$.
   Therefore $M_{1/3} \le 83/10$, giving canonical CR $\le 3(1 + \ln(83/5)) < \mathbf{11.429 < 23/2}$ (**integer $12$** vs. $700$), known i.i.d. $< \mathbf{24}$ (vs. $1401$), unknown finite $< \mathbf{70}$ (vs. $4201$), and unknown arbitrary $< \mathbf{141}$ (vs. $8403$).

---

## Theorem 2 & Theorem 3 — 5.51x Radius Collapse ($C_0 \le 161$) and 92x Single-Match Collapse ($C \le 469$)

1. **Lemma A.2 Radius Constant $C_0 \le 161$ (`lemma_a2_ceiling_recursion_bound`, `lemma_a2_c0_161_base_and_step`):** Using our $\alpha = 1/2$ open-ball packing ($f_c(x) = \max\{r_c/2 - d(c, x), 0\}$), optimal threshold $\gamma = 1/4$, base cutoff $Q_{\mathrm{base}} = 1280$, and non-floor ceiling recursion $q' = \lceil q/64\rceil$:
   - For $2 \le q \le 1280$: halved Lemma 2.2 gives $L(q) \le 4(q-1)R \le \frac{4\cdot 1279}{\sqrt{1280}}\sqrt{q}\,R < 143\sqrt{q}\,R < 161\sqrt{q}\,R$.
   - For $q \ge 1281$: $q' = \lceil q/64\rceil \le (q+63)/64 \le q/61$ (since $1281 + 63 = 21\cdot 64$ and $1281 = 21\cdot 61$), while $q' \ge q/64$ incurs zero floor loss on $1/\sqrt{q'}$. Hence $L(q) \le \big(32\sqrt{6} + \frac{4}{\sqrt{61}} \cdot 161\big)\sqrt{q}\,R < 160.68\sqrt{q}\,R < 161\sqrt{q}\,R$.
2. **$M_{1/2} \le 637/10$ and Optimal $\theta^* = 1/3$ Single-Match Constant $C \le 469$ (`optimal_bernoulli_theta_one_third`, `single_match_constant_469_collapse`):**
   - Running our non-circular cutoff-$1$ fixed-point proof at $\alpha = 1/2$ with $C_1^* = 637/10$ and exact square $A = (2/45)^2 = 4/2025$ gives $q \ge A(C_1^*)^2 > 8 \ge 4$, $\tau_{1/2} < 0.05$, and $C_{1,\mathrm{fixed}} < 63.466 < 637/10$ (**$84.7\times$ smaller** than Fan–Kang's $C_1 \approx 5395.3$).
   - Optimizing the Bernoulli-to-fixed-size conversion $t = \theta k/n$ minimizes $\frac{1}{\sqrt{\theta}(1-\theta)}$ at **$\theta^* = 1/3$** (proved algebraically for all $\theta \in [0, 1]$ via $\theta(1-\theta)^2 \le 4/27$), improving $2\sqrt{2} \to \frac{3\sqrt{3}}{2}$ ($8.1\%$ sharper) and yielding
     $$g_k \le \frac{3\sqrt{6}\,C_1}{n}\sqrt{\frac{n-k}{k}}\,\E[\OPT_\nu] < \frac{468.1}{n}\sqrt{\frac{n-k}{k}}\,\E[\OPT_\nu] < \frac{469}{n}\sqrt{\frac{n-k}{k}}\,\E[\OPT_\nu],$$
     a **$92.0\times$ collapse** below Fan–Kang's $C = 8 C_1 > 43{,}161$.

---

## Reproducibility

```powershell
python -W error contributions/2026-12-02_stochastic_metric_matching_sharp/src/verify_stochastic_metric_matching_sharp.py
lean -DwarningAsError=true contributions/2026-12-02_stochastic_metric_matching_sharp/lean/StochasticMetricMatchingSharp.lean
```
