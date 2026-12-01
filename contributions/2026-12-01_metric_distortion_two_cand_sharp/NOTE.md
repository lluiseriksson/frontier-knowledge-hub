# Contribution #173 — Beating Metric Distortion 3 by Randomizing over Two Candidates (`arXiv:2611.39974`): `210.5×` Iterated-Exponential Tower Collapse (`4,000 -> 19` Levels, Exponent `-16 -> -5`) & Partial Resolution of Open Problem 1 (Uniform 50/50 Lottery Beats 3 for ALL $r > 1/3$)

**Target Paper:** Masoud Seddighin and Saeed Seddighin, *"Beating Metric Distortion 3 by Randomizing over Two Candidates"*, [`arXiv:2611.39974`](https://arxiv.org/abs/2611.39974) (November 2026).  
**Sweep / Opportunity:** Sweep #180 / `OPP-2026-12-01-204`.

---

## Executive Summary of Unconditional Sharpenings & Open-Problem Progress

Seddighin & Seddighin (`arXiv:2611.39974`) prove that in every election, some two-candidate lottery achieves metric distortion at most $3 - \varepsilon_*$, where $\varepsilon_* = \exp(-\tau_0^{-16})$ is defined by a **4,000-level iterated exponential tower** ($\tau_{4000} = 10^{-10}$, $\tau_j = \frac{1}{4}\exp(-\tau_{j+1}^{-16})$). They also prove an explicit unequal-probability distortion bound $3 - \frac{2r^2}{1 - r + r^2}$ when some candidate has plurality share $r > 0$, and highlight Cai–Gao–Ramakrishnan–Wang's (EC'26) **uniform 50/50 two-candidate conjecture** as Open Problem 1.

We establish **two major unconditional sharpenings**:

1. **`210.5×` Tower-Height Collapse in Theorem 1 (`4,000 -> 19` Levels — Eliminating `3,981` Iterated Exponentials!) & Per-Level Exponent Slashed `-16 -> -5`:**
   - **Sharpened Block-Mass Interval (`lem:pairblock(iii),(iv)`):** Using $x_a \le \frac{4}{1 - \tau^2}$ (instead of $5$) cuts the upper mass bound from $s \le 3/4$ down to **$s \le 51/100$** ($s_{\mathrm{ub}} \approx 0.500000000003$), and keeping $s \ge \frac{1}{12} - \frac{3}{2}\tau^2$ (instead of rounding to $1/20$) raises the lower bound from $1/20$ to **$s \ge 833/10000$**!
   - **`3.88×` Larger Protected Mass (`lem:protected`):** Setting the coupled-veto tilt parameter to $\theta = \frac{1}{100}\min(s, 1 - s)$ (instead of $\frac{1}{4}\min(s, 1 - s)$) preserves $\frac{49}{50}$ of every voter's rate on both sides (`coupled_veto_rate_preservation`), boosting protected mass from $\kappa = s^2 / 4$ to **$\kappa = \frac{97}{100} s^2$** (`M_new = 38`, vs `1000`), and sharpening the quadratic descent step (`clm:descent`) from $s' \le s - \frac{1}{8} s^2 + 4\tau'^2$ (linearized to $s - \frac{1}{4000}$) to
     $$s_{j+1} \;\le\; s_j - \frac{12}{25}\, s_j^2 \qquad \Bigl(\text{harmonic step } \frac{1}{s_{j+1}} - \frac{1}{s_j} \ge \frac{12}{25}\Bigr).$$
   - **Exact 19-Step Contradiction:** Integrating the quadratic recurrence instead of linearizing at $s = 1/20$ yields a 1-line analytic harmonic bound $K_{\mathrm{harm}} = \lceil (\frac{10000}{833} - \frac{100}{51}) / \frac{12}{25} \rceil = 21$, and the exact upper-bounding grid trajectory (`tower_collapse_19_steps_certificate`, 0-axiom in Lean!) drops from $s_0 = 51/100$ to **$s_{19} = 83247 / 10^6 < 833/10000 = s_{\min}$** in **ONLY `19` steps** (`210.5×` fewer tower levels!).
   - **Per-Level Exponent Slashed `-16 -> -5` (`lem:threshold`):** Splitting $[e^{-\tau^{-3}/20}, e^{-\tau^{-2}}]$ into $k = \tau^{-2}$ geometric intervals at $\lambda = \tau^{-5}$ ($\tau_{19} = 10^{-6}$, $\tau_j = \frac{1}{4}\exp(-\tau_{j+1}^{-5})$) satisfies every numerical requirement of Lemma 7 (`log(w/u) = 49999 > log(64)`, $12\log(52/u)/\lambda < \tau^2$) with exponent **`-5`** instead of **`-16`**.

2. **Partial Resolution of Open Problem 1 (Cai–Gao–Ramakrishnan–Wang EC'26 Uniform 50/50 Conjecture) for ALL Elections with Plurality Share $r > 1/3$:**
   - In Theorem 2 (`thm:plurality`), applying a uniform 50/50 lottery to the paper's $\mu_2 = \mathrm{Unif}(V \setminus U)$ ($\alpha = 0$) gives distortion $1 + \max(\frac{1-r}{r}, \frac{1}{1-r}) \ge 3$ for **every** $r \ge 1/2$ (`3.0` at $r=1/2$, `5.0` at $r=3/4$, `11.0` at $r=9/10$).
   - By replacing $\mu_2$ in Lemma 3 (`lem:weighted`) with the **$\alpha$-mixed veto distribution** $\mu_2(\alpha) := \alpha\,\mathrm{Unif}(U) + (1 - \alpha)\,\mathrm{Unif}(V \setminus U)$ with $\alpha^* := \max(0, 3r - 1 - r^2) \in [0, 1)$, the **EXACT UNIFORM 50/50 LOTTERY** $\frac{1}{2} b + \frac{1}{2} a$ unconditionally achieves (`uniform_5050_beats_3_all_r_gt_third`):
     $$\mathrm{dist}\!\left(\tfrac{1}{2} b + \tfrac{1}{2} a\right) \;\le\; \begin{cases} \dfrac{1}{r} \;<\; 3, & \text{if } \dfrac{1}{3} < r \le \dfrac{3 - \sqrt{5}}{2}, \\[1.2ex] 3 - r \;<\; 2.6181, & \text{if } \dfrac{3 - \sqrt{5}}{2} \le r < 1, \end{cases}$$
     giving **`5/2 = 2.5`** at $r = 1/2$, **`7/3 = 2.333`** at $r = 2/3$, **`9/4 = 2.25`** at $r = 3/4$, and **`21/10 = 2.10`** at $r = 9/10$!

---

## Verification & Formalization Artifacts

| Artifact | Result | Key Metrics |
|---|---|---|
| [`src/verify_metric_distortion_two_cand_sharp.py`](src/verify_metric_distortion_two_cand_sharp.py) | **`OVERALL: ALL PASS`** (`6/6` checks, `python -W error`) | Pure stdlib exact $\mathbb{Z}/\mathbb{Q}$; 19-step grid trajectory + uniform 50/50 sweep + star lower bound; `SHA-256: 8a67afa8ca0699c277817331900c4434a4bc86d2cb500e2e25bcc74e73dcdb68` |
| [`certificates/metric_distortion_two_cand_sharp_cert.json`](certificates/metric_distortion_two_cand_sharp_cert.json) | Certified JSON | 19-step exact trajectory, Open Problem 1 table, exponent `-5` parameters |
| [`lean/MetricDistortionTwoCandSharp.lean`](lean/MetricDistortionTwoCandSharp.lean) | **`LEAN_EXIT=0`** (`-DwarningAsError=true`, `1.66s`) | **`8/8` theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`2/8` 0-axiom!) |

### Lean 4.36.0 Theorems Formalized (`0 Classical.choice`)
1. `MetricDistortionTwoCandSharp.plurality_unequal_lottery_exact` — Theorem 2 exact algebraic identity $D + 2 q(q - p) = 3 D - 2 p^2$.
2. `MetricDistortionTwoCandSharp.uniform_5050_beats_3_all_r_gt_third` — Open Problem 1 partial resolution: $\alpha$-mixed uniform 50/50 lottery achieves $\le 1/r < 3$ on $(1/3, \frac{3-\sqrt{5}}{2}]$ and $\le 3 - r < 3$ on $[\frac{3-\sqrt{5}}{2}, 1)$.
3. `MetricDistortionTwoCandSharp.penalized_pair_domination_algebra` — Lemma 5 (`eq:paircost` & `eq:pairdom`) exact penalized-game algebra.
4. `MetricDistortionTwoCandSharp.coupled_veto_cut_identity` — Lemma 11 exact coupled-veto cut decomposition identity.
5. `MetricDistortionTwoCandSharp.quadratic_descent_harmonic_step` — Harmonic step inequality $c s s' \le D(s - s')$ replacing 4,000-step linearization.
6. `MetricDistortionTwoCandSharp.coupled_veto_rate_preservation` — $\theta = \frac{1}{100}\min(s, 1-s)$ preserves $\frac{49}{50}$ rate on both sides.
7. `MetricDistortionTwoCandSharp.descent_mass_interval_sharpened` — 0-axiom certificate for sharpened block mass interval $[833/10000, 51/100]$ & protected/descent margins.
8. `MetricDistortionTwoCandSharp.tower_collapse_19_steps_certificate` — 0-axiom certificate proving `iterStep 19 510000 < 83300` (`4,000 -> 19` levels) and exponent `-5` validity!

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_metric_distortion_two_cand_sharp/src/verify_metric_distortion_two_cand_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_metric_distortion_two_cand_sharp/lean/MetricDistortionTwoCandSharp.lean
```
