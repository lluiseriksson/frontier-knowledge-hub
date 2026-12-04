# All-$i$ Divided-Difference & Discrete B-Spline Generalization of Hilbert Coefficients for Cohen–Macaulay Modules (`arXiv:2612.05036`)

- **Target Paper:** Yukio Nakamura, Kaori Shimada, and Kouki Yoshida, *Hilbert Coefficients of Cohen--Macaulay Graded Modules with Pure Resolutions*, `arXiv:2612.05036` (`math.AC`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact-`Fraction` Python verifier: [verify_pure_res_hilbert_coeffs.py](src/verify_pure_res_hilbert_coeffs.py) (`python -W error`, `OVERALL: ALL PASS`, `1,313 ms`, deterministic SHA-256 `acbb8dad5230d65623422351f2bc5237fe0f7b7201c7acbda15ad3104449f480`)
  - Deterministic certificate: [pure_res_hilbert_coeffs_cert.json](certificates/pure_res_hilbert_coeffs_cert.json)
  - Zero-dependency constructive Lean 4.36.0 formalization: [PureResHilbertCoeffs.lean](lean/PureResHilbertCoeffs.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` axiom-free)

---

## 1. Main New Results (Generalizing Proposition 3.7, Lemma 4.3 & Theorem B from $i = 0, 1, 2$ to ALL $i \ge 0$)

In `arXiv:2612.05036`, Nakamura, Shimada, and Yoshida establish Theorem A expressing every Hilbert coefficient $e_i(M)$ of a Cohen–Macaulay graded module with pure resolution of type $d = (d_0 < \dots < d_p)$ via the symmetric-group cycle-index polynomial $\tau_i(\delta^d_{i,1}, \dots, \delta^d_{i,i})$, but restrict their vanishing criterion (Proposition 3.7), pure-diagram monotonicity (Lemma 4.3), and Boij–Söderberg range bounds (Theorem B / Theorem 4.5) to **$i \in \{0, 1, 2\}$**.

Recognizing that the sum in Lemma 3.2 (line 278) is **precisely the $p$-th Newton divided difference**
$$e_i(\pi(d)) = \left(\prod_{j=1}^p (d_j - d_0)\right)\cdot [d_0, d_1, \dots, d_p]\,\binom{\cdot}{p + i},$$
we obtain a **completely elementary, purely discrete proof generalizing every theorem of the paper from $i \le 2$ to ALL integers $i \ge 0$**:

### Theorem 1 (Positive Discrete B-Spline Representation for ALL $i \ge 0$)
For every strictly increasing sequence of integers $d = (d_0 < d_1 < \dots < d_p)$, define the discrete B-spline weights $w_d(a)$ recursively by $w_{(d_0)}(a) = \mathbf{1}_{a = d_0}$ and
$$w_{(d_0, \dots, d_p)}(a) = \frac{1}{d_p - d_0} \sum_{b = d_0}^{a} \Big(w_{(d_0, \dots, d_{p-1})}(b) - w_{(d_1, \dots, d_p)}(b)\Big).$$
Then $w_d(a) > 0$ for every integer $a \in [d_0, d_p - p]$ (and $0$ outside), $\sum_a w_d(a) = \frac{1}{p!}$, and by the iterated forward-difference identity $\Delta^p \binom{a}{p + i} = \binom{a}{i}$ (Lean `T1`, `T2`),
$$e_i(\pi(d)) = \left(\prod_{j=1}^p (d_j - d_0)\right) \sum_{a = d_0}^{d_p - p} w_d(a)\,\binom{a}{i} \qquad (\forall\ i \ge 0),$$
identifying the exact $h$-vector of the pure diagram $\pi(d)$ as $h_a(\pi(d)) = \left(\prod_{j=1}^p (d_j - d_0)\right) w_d(a) > 0$.

### Theorem 2 (All-$i$ Nonnegativity & Exact Vanishing Criterion — Generalizing Proposition 3.7)
For every pure resolution of type $d = (d_0 < \dots < d_p)$ with $d_0 \ge 0$ and **every integer $i \ge 0$**:
1. $e_i(\pi(d)) \ge 0$;
2. For every $i \ge 1$,
   $$e_i(\pi(d)) = 0 \iff d_p \le p + i - 1 \iff \mathrm{reg}(\pi(d)) < i$$
   (Lean `T3`–`T5`). By Eisenbud–Schreyer (Theorem 4.4), every Cohen–Macaulay graded module $M$ generated in nonnegative degrees ($\underline{d}_0(M) \ge 0$, **even without $\underline{d}_0 = \overline{d}_0$**) satisfies $e_i(M) \ge 0$ for all $i \ge 0$, and $e_i(M) = 0 \iff \overline{d}_p(M) \le p + i - 1 \iff \mathrm{reg}(M) < i$!

### Theorem 3 (All-$i$ Monotonicity & Boij–Söderberg Bounds — Generalizing Lemma 4.3 & Theorem B to ALL $i \ge 0$)
By the fundamental Newton divided-difference unit-step identity (Lean `T7`):
$$\big([d_0, \dots, d_k + 1, \dots, d_p] - [d_0, \dots, d_k, \dots, d_p]\big)\binom{\cdot}{p + i} = [d_0, \dots, d_k, d_k + 1, \dots, d_p]\binom{\cdot}{p + i} = \sum_{a = d_0}^{\max(d_p, d_k+1) - p - 1} w_{d \cup \{d_k+1\}}(a)\,\binom{a}{i - 1} \ge 0$$
for **every $i \ge 1$ and every $k = 0, \dots, p$** (with equality iff $\max(d_p, d_k + 1) \le p + i - 1$). Consequently:
1. The normalized divided difference $\frac{\tau_i(\delta^d_{i,1}, \dots, \delta^d_{i,i})}{(p+i)!\, i!} = [d_0, \dots, d_p]\binom{\cdot}{p+i}$ is **monotone nondecreasing** in $d$ for **all $0 \le d \le d'$ and all $i \ge 0$** (even without $d_0 = d'_0$!).
2. Whenever $d \le d'$ and $d_0 = d'_0 \ge 0$, $e_i(\pi(d)) \le e_i(\pi(d'))$ for **ALL $i \ge 0$** (Lean `T20`).
3. **All-$i$ Boij–Söderberg Range Theorem:** For every Cohen–Macaulay graded $R$-module $M$ of codimension $p$ with $\underline{d}_0(M) = \overline{d}_0(M) \ge 0$ and **EVERY integer $i \ge 0$** (Lean `T8`):
   $$\frac{\prod_{k=1}^p (\underline{d}_k - \underline{d}_0)}{(p + i)!\, i!}\,\tau_i\!\left(\delta^{\underline{d}}_{i,1}, \dots, \delta^{\underline{d}}_{i,i}\right) \;\le\; \frac{e_i(M)}{\mu(M)} \;\le\; \frac{\prod_{k=1}^p (\overline{d}_k - \overline{d}_0)}{(p + i)!\, i!}\,\tau_i\!\left(\delta^{\overline{d}}_{i,1}, \dots, \delta^{\overline{d}}_{i,i}\right).$$
4. **Sharpness of $\underline{d}_0 = \overline{d}_0$:** The counterexample $d = (0, 2, 3) \le d' = (1, 2, 3)$ gives $e_0(\pi(d)) = 3 > 1 = e_0(\pi(d'))$ and $e_1(\pi(d)) = 2 > 1 = e_1(\pi(d'))$ (Lean `T15`), proving $\underline{d}_0 = \overline{d}_0$ cannot be dropped in Theorem B.

### Theorem 4 (Shifted $m$-Linear Formula Extending Theorem 3.10)
For any shifted $m$-linear pure resolution $d = (d_0, d_0 + m, \dots, d_0 + m + p - 1)$ ($d_0 \ge 0, m \ge 1$) and every $i \ge 0$,
$$e_i(M) = \beta_0 \sum_{r = 0}^{\min(i, m - 1)} \binom{d_0}{i - r} \binom{m + p - 1}{p + r} \binom{p + r - 1}{p - 1},$$
recovering Theorem 3.10 at $d_0 = 0$ and Burch's Example 3.11 ($e_i = (i+1)\binom{m+1}{i+2}$) at $d_0 = 0, p = 2$ (Lean `T12`–`T14`, `T19`).

---

## 2. Independent Verification Summary

- **Exact `Fraction` Verifier (`1,313 ms`, zero floats):** Certifies 3-way equivalence (Herzog–Kühl == Theorem A == Discrete B-spline), strict positivity $w_d(a) > 0$, total mass $1/p!$, and exact all-$i$ vanishing criterion across all pure types for $p = 1..5, d_p \le 8, i = 0..5$; exact Newton step identity & all-$i$ monotonicity for $p = 1..4, i = 1..5$; sharpness counterexample $(0,2,3) \le (1,2,3)$; Boij–Söderberg convex combinations for $i = 0..6$; and shifted $m$-linear formula across `875` parameter tuples.
- **Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, `3` axiom-free: `T13`, `T15`, `T16`):** Constructively proves $\Delta^p \binom{a}{p+i} = \binom{a}{i}$, $\binom{a}{i} = 0 \iff a < i$, all-$i$ vanishing threshold, Boij–Söderberg convex bounds, Proposition 3.7 $\tau_2$ increment & minimal-sum identities, Theorem 3.10 telescoping, Burch's formula, and $p = 1$ hockey-stick identity.
