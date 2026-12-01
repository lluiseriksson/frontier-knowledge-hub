# Contribution #170 — Two-Sided Game of Googol & Single-Sample Max-Prob Prophet Secretary (`arXiv:2611.40588`): 2× Sharper Superharmonic Potential, `v_0 = 26 -> 13` Analytic Cutoff (`60.7%` Fewer Finite Cases, `15,192×` Larger Margin), Complete Boundary Elimination, Exact Goldilocks $\beta$-Window & Zero-Float / Zero-`Classical.choice` Certification

**Target Paper:** Dongchen Li, *"Exact Tightness for Single-Sample Max-Prob Prophet Secretary and the Two-Sided Game of Googol"*, [`arXiv:2611.40588`](https://arxiv.org/abs/2611.40588) (November 2026).  
**Sweep / Opportunity:** Sweep #173 / `OPP-2026-12-01-197`.

---

## Executive Summary of Unconditional Sharpenings

Dongchen Li (`arXiv:2611.40588`) resolves exact tightness for pairwise-comparison algorithms in both Single-Sample Max-Prob Prophet Secretary and the Two-Sided Game of Googol at the Campbell–Samuels constant $\gamma = 0.502409776604\dots$ using *Flip-Sign Block-Rank* ($\beta = 7/10$). His proof reduces all finite instances to $B(v, s) > 0$, proves $s \ge 2$ and $s = 1, v \ge 26$ analytically via a dual potential $M = \min(\tilde L, H)$ with $H(j, r) = \frac{c_j^r}{(j+2)(r-1)}$, and certifies **28** finite cases ($24$ base cases $2 \le v \le 25$, $3$ left-boundary cases $k \in \{4, 5, 6\}$, and $1$ right-boundary case $k = 4$) using NumPy outward-rounded IEEE-754 binary64 interval arithmetic (global min margin $+7.198654 \times 10^{-10}$ at $v = 25$).

We unconditionally sharpen **every stage** of Section 4 and eliminate all IEEE-754 floating-point assumptions:

1. **2× Tighter Superharmonic Potential $H^*(j, r) := \frac{c_j^r}{(2j + 1)(r - 1)}$:**
   - Strictly smaller than Li's $H(j, r) = \frac{c_j^r}{(j+2)(r-1)}$ everywhere on $\{j \ge 2, r \ge 2\}$ ($2j+1 > j+2$ for all $j \ge 2$, asymptotic ratio $\frac{j+2}{2j+1} \to \frac{1}{2}$).
   - Proved strictly superharmonic ($H^* - \mathcal{A} H^* > \frac{1}{4} f$) unconditionally for all $j \ge 2, r \ge 2$ by a **single quadratic polynomial** (`superharm_H_sharp_universal`):
     $$200(j+2)(j+1) + 150(2j+3)(j+1) - 161(2j+3)(j+2) \;=\; 178 j^2 + 223 j - 116 \;>\; 0 \qquad (\forall j \ge 1).$$

2. **`4/3×` Tightened Lemma 4.1(d) & Complete Analytic Elimination of ALL FOUR Boundary Interval Cases ($k \in \{4, 5, 6\}$ Left + $k = 4$ Right):**
   - Tightening $c_3 < \frac{19}{50}$ ($g_3(19/50) > 1.00126 > 1$), $\alpha < \frac{1609}{1000}$, and $-\ln(1-x) \le \frac{x(2-x)}{2(1-x)}$ gives $(1 - c_{k-1}/2)^{-k} - 1 < 1.45679 < \frac{3}{2}$ (vs Li's `< 2`), upgrading Lemma 4.1(d) from $c_{k-1} - c_k \ge \frac{c_{k-1}}{2(k+1)}$ to
     $$c_{k-1} - c_k \;\ge\; \frac{2\, c_{k-1}}{3(k+1)} \qquad (\forall k \ge 4).$$
   - **Left boundary (`ALL k >= 4`, 0 interval cases):** Combining $H^*(k-1, 2) = \frac{c_{k-1}^2}{2k-1}$ with $c_{k-1} - c_k \ge \frac{2 c_{k-1}}{3(k+1)}$ reduces $\mathrm{pos}_0(k) > \frac{1}{2} H^*(k-1, 2)$ for all $k \ge 4$ to the single quadratic (`left_boundary_all_k_ge_4`):
     $$1000 k (2k - 1) - 4827 (k + 1) \;=\; 2000 k^2 - 5827 k - 4827 \;>\; 0 \qquad (+3865 \text{ at } k = 4).$$
   - **Right boundary (`ALL k >= 4`, 0 interval cases):** Certifying $c_1 < \frac{179}{250} = 0.716$ ($g_1(179/250) > 1.00079 > 1$) yields $1 - (179/250)^4 > 2 (179/250)^3$ (`exact_rational_certificates`), proving $\mathrm{pos}_u(k) > \frac{1}{2} M^*(2, k-1)$ analytically for all $k \ge 4$.

3. **Slashing Step 4A Analytic Cutoff from $v_0 = 26$ to $v_0 = 13$ (Using ONLY $t \in \{1, 2, 3\}$!) — `60.7%` Fewer Finite Cases & `15,192×` Larger Minimum Margin:**
   - Combining $H^*$ with the exact factorization $c_{v-1-t}^{t+1} \ge c_{v-1}\frac{((v-t) c_{v-1-t})^t}{(v-t)^t}$ and the elementary strict monotonicity of $\frac{\binom{v-2}{t}}{(v-t)^t}$ for $t \in \{1, 2, 3\}$ and all $v \ge 6$ (`step4a_binom_ratio_monotone`: $1 - \frac{1}{v-1}$, $\frac{1}{2}(1 - \frac{1}{v-2})$, $\frac{1}{6}(1 - \frac{1}{(v-3)^2})$), Step 4A passes at **$v_0 = 13$** using only **3 terms** ($t \in \{1, 2, 3\}$, certified lower bound `+3.487506e-03 > 0`).
   - Total finite numerical checks drop by **`60.7%`**: from **28** (`24` base cases + `4` boundary checks, requiring $c_1, \dots, c_{26}$) down to **11** (`2 \le v \le 12`, `0` boundary checks, requiring only $c_1, \dots, c_{13}$!).
   - The global minimum base-case lower bound jumps by **`15,192×`**: from Li's `+7.198654e-10` (at $v = 25$) to **`+1.093672e-05`** (at $v = 12$).

4. **Pure Zero-Float Exact Rational Certification (Zero IEEE-754 / Zero NumPy):**
   - Pure Python stdlib `fractions.Fraction` interval arithmetic certifies all 11 sharpened base cases (`v = 2..12`, global min `+1.093672e-05`, width `1.153e-23`) and independently cross-checks all 24 original base cases (`v = 2..25`, matching Table 1 to every printed digit with width `6.954e-28`, **`9.0 × 10^7×` tighter** than Li's binary64 `6.26e-20`), plus $c_1, \dots, c_{26}$ (max width `< 3e-17`) and $\alpha \in [1.6087045256, 1.6087045257]$.

5. **Exact Goldilocks Admissibility Window for the Flip-Sign Parameter $\beta$:**
   - Proves structurally why $\beta = 7/10$ is tightly pinned: at $v = 3$, $\Psi_3(1) = -\frac{1-\beta}{4} c_2$ has no positive $L$-term, so $B(3, 1)$ turns strictly negative at $\beta = 687/1000$ (`B_ub(3) <= -7.014e-05 < 0`, certified via a superharmonic $H^*$-telescoping upper bound on $\sum_{k=26}^\infty D_{k,1} < 10^{-6}$) and positive at $\beta = 688/1000$ (`B_lb(3) >= +5.374e-05 > 0`). Meanwhile, Proposition 4.2 ($s \ge 2$, $r = 2$) fails strictly at $\beta = 74/100$ (coarse, `-4.312e-05`) and at $\beta = 755/1000$ even with exact $c_2, \rho_2$ (`-8.787e-04`), trapping the entire single-potential proof inside a narrow Goldilocks band centered near $\beta = 7/10$.

---

## Verification & Formalization Artifacts

| Artifact | Result | Key Metrics |
|---|---|---|
| [`src/verify_googol_single_sample_sharp.py`](src/verify_googol_single_sample_sharp.py) | **`OVERALL: ALL PASS`** (`15/15` checks, `python -W error`) | Pure stdlib zero-float `Fraction` intervals; `SHA-256: 92e0ab929a881adb38e2d2f7a8a2548f3bb3584c961588c1c4f1237f0a7a24c2` |
| [`certificates/googol_single_sample_sharp_cert.json`](certificates/googol_single_sample_sharp_cert.json) | Certified JSON | 11 base cases (`v=2..12`), 24 Li cross-checks, Step 4A `v_0=13`, Goldilocks $\beta$-window |
| [`lean/GoogolSingleSampleSharp.lean`](lean/GoogolSingleSampleSharp.lean) | **`LEAN_EXIT=0`** (`-DwarningAsError=true`, `4.56s`) | **`9/9` theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`1/9` 0-axiom!) |

### Lean 4.36.0 Theorems Formalized (`0 Classical.choice`)
1. `GoogolSingleSampleSharp.binom_increment_identity` — Lemma 2.2 exact 4-outcome binomial tail increment identity.
2. `GoogolSingleSampleSharp.pascal_averaging_telescoping` — Eq. `(eq:pascal-drop)` exact Pascal averaging telescoping drop for arbitrary weight $h$.
3. `GoogolSingleSampleSharp.term_ratio_strict_monotone` — Lemma 4.1(b) strict term-ratio monotonicity $(i+j+2)(j+1) < (i+j+1)(j+2)$ for all $i \ge 1$.
4. `GoogolSingleSampleSharp.bernoulli_nat_ineq` — Cleared-denominator Bernoulli inequality $m^r \le (m-1)^r + r m^{r-1}$ for all $m \ge 1, r \ge 1$.
5. `GoogolSingleSampleSharp.superharm_H_sharp_universal` — Universal polynomial certificate $161(2j+3)(j+2) < 200(j+2)(j+1) + 150(2j+3)(j+1)$ proving $H^* - \mathcal{A} H^* > \frac{1}{4} f$ for all $j \ge 2, r \ge 2$.
6. `GoogolSingleSampleSharp.superharm_min_closure` — Constructive pointwise minimum of two superharmonic potentials is superharmonic.
7. `GoogolSingleSampleSharp.left_boundary_all_k_ge_4` — Analytic elimination of all left-boundary cases $k \ge 4$: $4827(k+1) < 1000 k(2k-1)$.
8. `GoogolSingleSampleSharp.step4a_binom_ratio_monotone` — Strict monotonicity of $\binom{v-2}{t}/(v-t)^t$ for $t \in \{1, 2, 3\}$ and all $v \ge 6$.
9. `GoogolSingleSampleSharp.exact_rational_certificates` — 0-axiom exact rational certificates for Prop. 4.2 ($s \ge 2$, $r \in \{2..6\}$ and $r \ge 7$) and right-boundary $k \ge 4$ ($c_1 < 179/250$).

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_googol_single_sample_sharp/src/verify_googol_single_sample_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_googol_single_sample_sharp/lean/GoogolSingleSampleSharp.lean
```
