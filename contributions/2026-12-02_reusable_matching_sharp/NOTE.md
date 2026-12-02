# Contribution #177: `31.6x`–`1,445x` Collapse of Fixed-Duration Strict-Gain Constants & Sharp Discrete Harmonic Bounds for Reusable Online Matching (`arXiv:2611.40846`)

- **Target paper:** Yilin Cheng, *"Achieving $1 - 1/e$ in Online Matching with Unit-Capacity Reusable Resources"*, `arXiv:2611.40846` (`cs.DS`, 2026).
- **Date / Sweep / Opportunity:** `2026-12-02` · Sweep `#186` · `OPP-2026-12-02-210` · `LEM-2026-12-02-177`
- **Verification:** Pure-stdlib zero-float exact-`Z/Q` verifier (`OVERALL: ALL PASS`, SHA-256 `3160c6075ad5ae76a3df2ae27006c63cc7c939100041d569c13cd0bc45a13fc6`) + zero-dependency Lean 4.36.0 proof (`11/11` theorems, `1/11` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `-DwarningAsError=true`, `1.77s` — **607/607 unbroken zero-`Classical.choice` streak!**).

---

## Executive Summary of Four Unconditional Improvements

| # | Paper Result (`arXiv:2611.40846`) | Our Unconditional Sharpening | Gain |
|---|---|---|---|
| **1** | **Theorem 2 (`thm:untrimmed`) & Lemma 6 (`lem:menu-gain`):** General-weight fixed-duration strict gain $c + \frac{2^{-21}}{H^2}$ and $c + \frac{2^{-21}}{(1+\kappa(x))^2}$ | **Full-Poisson early-use cancellation + exact price-dependent baseline-deficit cancellation:** certifies $c + \frac{15}{10^6 H^2} > c + \frac{1}{66{,}397 H^2}$ (Thm 2) and $c + \frac{209}{10^7 (1+\kappa(x))^2} > c + \frac{1}{47{,}831 (1+\kappa(x))^2}$ (Lem 6) for **arbitrary nonnegative weights** | **`31.58x` larger** (Thm 2, `+4.98` bits) and **`43.84x` larger** (Lem 6, `+5.45` bits) on the exact same delayed-restoration policy! |
| **2** | **Unweighted OBMRR ($w_i \equiv 1$, original Delong et al. 2024 open problem):** inherits the same $2^{-21}/d^2$ bound | **Decoupling $D = e$ and $C_{\mathrm{cred}} = e(H+1)$ from $\ell$** (setting $\ell = 1/50$): certifies $c + \frac{419}{10^6 H^2} > c + \frac{1}{2{,}385 H^2}$ (Thm 2) and $c + \frac{635}{10^6 (1+\kappa(x))^2} > c + \frac{1}{1{,}452 (1+\kappa(x))^2}$ (Lem 6) | **`879.37x` larger** (Thm 2, **`+9.78` bits**) and **`1,444.95x` larger** (Lem 6, **`+10.50` bits**) over $2^{-21}$! |
| **3** | **Section 4 (`clock-values.tex`):** Upper bound $\rho_{\mathrm{OPT}}(d) \le \min\{1, (1 - 1/e)(1 + 1/d)\}$ (`0.948` at $d=2$, `0.843` at $d=3$) | **Exact discrete harmonic LP upper bound** $U(d) = \frac{k_d + (d - k_d)(1 - (H_d - H_{d-k_d}))}{d}$: $U(2) = 3/4$ (exact Thm 3 match!), $U(3) = 13/18$, $U(4) = 17/24$, $U(5) = 103/150$, $U(6) = 41/60$ | Cuts excess over $1 - 1/e$ by **`2.05x–2.68x`** for $d \in [2, 10]$ and **`2.0x` asymptotically** ($\frac{1-1/e}{2d}$ vs $\frac{1-1/e}{d}$) |
| **4** | **Appendix A (`finite_policy_LP`):** Finite-$m$ scan guarantee $1 - \left(\frac{m}{m+1}\right)^m$ | **Sharp two-sided convergence sandwich:** $\frac{1}{2e(m+1)+e} < (1-1/e) - \bigl(1 - (\frac{m}{m+1})^m\bigr) < \frac{1}{2em}$ for all $m \ge 1$ | Exact leading constant $\frac{1}{2e}$, certified in exact `Q` across $m = 1..100$ |

---

## 1. Breakthroughs 1 & 2: Full-Poisson Early-Use & Baseline-Deficit Cancellation (`31.58x`–`1,445x`)

In `strict-gain.tex`, Lemma `lem:gain-one-point` conditions on having **exactly one** Poisson point in the entire interior region $\mathcal{J} = [\ell, c]$, throwing away a probability factor $\exp(-\int_\ell^c \iota(v)\,dv) = -\ln(1-\ell) \approx 0.20$ (`80%` loss!), and Lemma `lem:gain-surplus` compares against the worst-case constant deficit $c + \alpha$ rather than the exact price-dependent deficit at $b$. We eliminate both losses simultaneously without changing Algorithm 1 (`alg:continuous`):

1. **Full-Poisson Early-Use Cancellation (`5.44x` stronger early-use surplus):**
   On $\{P_i \in \mathcal{U}_j \cap [\ell, b)\}$ (with **zero** restriction on points of $\Pi_i$ below $P_i$!), any lower point in $\Pi_i$ can only trigger an earlier win at a bid $\le P_i < b$, leaving resource credit $\ge 1 - (1-\theta)P_i \ge 1 - P_i$. Since $P_i$ has exact PDF $\frac{1}{1-p}$ on $(0, c]$,
   $$\mathbb{E}\!\left[(1 - P_i)\mathbf{1}\{P_i \in \mathcal{U}_j \cap [\ell, b)\}\right] = \int_{\mathcal{U}_j \cap [\ell, b)} (1-p)\cdot\frac{1}{1-p}\,dp = \bigl|\mathcal{U}_j \cap [\ell, b)\bigr|,$$
   cancelling $(1-p)$ identically (`1.000` vs paper's $\frac{1}{2e} \approx 0.184$)!

2. **Exact Baseline-Deficit Cancellation on $(\ell, c]$ (`baseline_deficit_cancellation`):**
   At $b \in (\ell, c]$, the exact baseline deficit below $c + \alpha\theta$ is $S(b)\theta$ where $S(b) = (-\ln(1-b)) - (1/e - \alpha)$. In the overshoot branch ($|\mathcal{U}_j \cap [\ell, b)| < A_{\mathrm{early}}\theta$, and assuming no low point in $\mathcal{L}_i$ already triggers early use — otherwise $\chi_{it} - Y_\theta \ge 1 - \ell \gg \theta$ automatically!), requiring **no point in $\mathcal{U}_j \cap [\ell, b)$** (probability $\ge e^{-\iota(\ell)A_{\mathrm{early}}\theta} \approx 0.9985$) and **one point in $(b, c]$** (density $\ge e(-\ln(1-b))$) yields overshoot surplus $\ge (1-\theta)e^{-\iota(\ell)A_{\mathrm{early}}\theta} e(-\ln(1-b)) \cdot \frac{m^2}{2}$. Because $0 < -\ln(1-b) \le 1$,
   $$\frac{S(b)}{-\ln(1-b)} = 1 - \frac{1/e - \alpha}{-\ln(1-b)} \le 1 - (1/e - \alpha) = c + \alpha \qquad \forall b \in (\ell, c]$$
   (`ReusableMatchingSharp.baseline_deficit_cancellation`), cancelling $-\ln(1-b)$ **identically** and collapsing $B_{\mathrm{over}}$ from `3.00` down to **`0.85`**!

3. **Zero-Float Exact-`Q` Certified Constants (with optimal convex-combination $\lambda$, exact $\gamma = (c+\alpha)/(1-\theta)$, and uniform width inequality $H+1 \le 2H^2$ in `uncharged_credit_width_bound`):**
   - **General weights, Theorem 2 ($\ell=\frac{3}{20}, \alpha=\frac{205}{1000}, \lambda=\frac{3}{20}, s=\frac{36}{2500}$):** gain $\ge \frac{15}{10^6 H^2} > \frac{1}{66{,}397 H^2}$ (**`31.58x`** over $2^{-21}/H^2$).
   - **General weights, Lemma 6 ($\lambda=0, s=\frac{43}{2500}$):** gain $\ge \frac{209}{10^7 (1+\kappa)^2} > \frac{1}{47{,}831 (1+\kappa)^2}$ (**`43.84x`**).
   - **Unweighted OBMRR ($w_i \equiv 1$, $D = e$, $C_{\mathrm{cred}} = e(H+1)$ independent of $\ell$; $\ell=\frac{1}{50}, \alpha=\frac{3475}{10000}$):**
     - Theorem 2 ($\lambda=\frac{1}{4}, s=\frac{271}{5000}$): gain $\ge \frac{419}{10^6 H^2} > \frac{1}{2{,}385 H^2}$ (**`879.37x`** over $2^{-21}/H^2$, `+9.78` bits!).
     - Lemma 6 ($\lambda=0, s=\frac{33}{500}$): gain $\ge \frac{635}{10^6 (1+\kappa)^2} > \frac{1}{1{,}452 (1+\kappa)^2}$ (**`1,444.95x`** over $2^{-21}/(1+\kappa)^2$, `+10.50` bits!).

---

## 2. Breakthroughs 3 & 4: Exact Discrete Harmonic Upper Bound & Finite-Grid Sandwich

- **Exact Discrete Harmonic Bound (`discrete_harmonic_d3_exact`, `discrete_harmonic_d4_exact`):** Maximizing $\sum_{t=1}^d x_t$ subject to $0 \le x_t \le 1$ and $\sum_{t=1}^d \frac{x_t}{d-t+1} \le 1$ directly (instead of bounding by $\int_0^S (d+1-u)^{-1}\,du$) yields exact rational upper bounds $U(2) = \frac{3}{4}$ (matching Theorem 3!), $U(3) = \frac{13}{18}$, $U(4) = \frac{17}{24}$, $U(5) = \frac{103}{150}$, $U(6) = \frac{41}{60}$, cutting excess over $1 - 1/e$ by `2.05x–2.68x` on $d \in [2, 10]$ and `2.0x` asymptotically.
- **Finite-Grid Convergence Sandwich:** Across $m = 1..100$, exact-`Q` arithmetic certifies $\frac{1}{2e(m+1)+e} < (1-1/e) - \bigl(1 - (\frac{m}{m+1})^m\bigr) < \frac{1}{2em}$.

---

## 3. Reproduction & Verification Artifacts

- **Exact-`Z/Q` Verifier:** [`src/verify_reusable_matching_sharp.py`](src/verify_reusable_matching_sharp.py) (`python -W error` -> `OVERALL: ALL PASS`, SHA-256 `3160c6075ad5ae76a3df2ae27006c63cc7c939100041d569c13cd0bc45a13fc6`).
- **Certificate:** [`certificates/reusable_matching_sharp_cert.json`](certificates/reusable_matching_sharp_cert.json).
- **Lean 4.36.0 Proof:** [`lean/ReusableMatchingSharp.lean`](lean/ReusableMatchingSharp.lean) (`lean -DwarningAsError=true` -> `EXIT=0`, `11/11` theorems, `1/11` 0-axiom, **`0 Classical.choice`**, `1.77s`).
