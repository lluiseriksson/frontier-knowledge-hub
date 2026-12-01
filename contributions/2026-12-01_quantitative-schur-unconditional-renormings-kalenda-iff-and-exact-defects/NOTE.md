# 1-Symmetric and 1-Unconditional Renormings of $\ell_1$, Exact Iff Rigidity of Kalenda's Condition on $\mathbb{K} \oplus_N \ell_1(\mathbb{K})$, and Exact Quantitative Additivity Defects

- **Target paper:** Daniel Núñez-Alarcón, Daniel Pellegrino, & Diana Marcela Serrano-Rodríguez, *"Sharp constants in the quantitative Schur property"* (`arXiv:2611.38260`).
- **Date:** `2026-12-01`
- **Verification stack:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}/\mathbb{Q}(\sqrt{2})$ Python verifier: `src/verify_quantitative_schur_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `a422b8256a8343531d17f5bdf08bcaa8fd17023ef1e5428aa207d07e327d93a3`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/QuantitativeSchurSharp.lean` (`10/10` theorems compiled with `-DwarningAsError=true`, `EXIT 0`, `2.52s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all `10/10` theorems, with `1/10` literally **0-axiom**).

---

## Executive Summary

Núñez-Alarcón, Pellegrino, and Serrano-Rodríguez (`arXiv:2611.38260`) resolve Cúth–Kalenda's and Kalenda's open questions (`Question 9.2` and `Question 9.3`) by: (i) exhibiting a non-unconditional renorming $\|\cdot\|_{a,b}$ (`eq:norm`) of $\ell_1(\mathbb{K})$ attaining every pair $(a, b)$ in the Kalenda admissible region $1 \le a \le b \le 2a + 1$ with $\SubSch(X) = \StrSch(X) = a$ and $\Sch(X) = d(X, \ell_1(\mathbb{K})) = b$; and (ii) proving (`Proposition 3`) that $\mathbb{K} \oplus_p \ell_1(\mathbb{K})$ ($1 < p < \infty$) is $1$-Schur and $1$-strong Schur yet fails Kalenda's asymptotic additivity condition (`eq:add`) via the witness $z_n = (1, e_n)$.

In this note we establish **four unconditional structural sharpenings and exact quantitative theorems**:

1. **Theorem 1 (1-Symmetric & 1-Unconditional Realization of the Full Admissible Schur Region + Optimal Diagonal Scaling):**
   - On the entire lower region $1 \le a \le b \le 2a$, the **1-symmetric** Ky-Fan-2 renorming
     $$\|u\|_{a,b}^{\mathrm{sym}} := \max\bigl\{\|u\|_1,\; a\|u\|_{(2)},\; b\|u\|_\infty\bigr\}, \qquad \|u\|_{(2)} := \sup_{i \ne j}(|u_i| + |u_j|),$$
     on $\ell_1(\mathbb{K})$ realizes $\SubSch(X) = \StrSch(X) = a$ and $\Sch(X) = d(X, \ell_1(\mathbb{K})) = b$ with unconditional and symmetry constants **identically equal to $1$**.
   - On the entire upper region $2a \le b \le 2a + 1$, the **1-unconditional** renorming on $\mathbb{K} \oplus \ell_1(\mathbb{K}) \cong \ell_1(\mathbb{K})$
     $$\|(\beta, u)\|_{a,b}^{\mathrm{unc}} := \max\bigl\{|\beta|,\; \|u\|_1,\; (b - 2a)|\beta| + 2a\|u\|_\infty\bigr\}$$
     realizes $\SubSch(X) = \StrSch(X) = a$ and $\Sch(X) = b$ with unconditional constant **identically equal to $1$**.
   - Under the diagonal isomorphism $T_\theta(\beta, u) = (\theta\beta, u) : X_{a,b}^{\mathrm{unc}} \to \ell_1(\mathbb{K})$, the exact distortion satisfies
     $$\|T_\theta\|\,\|T_\theta^{-1}\| = \max\Bigl(1 + \frac{1}{\theta},\; 2a(\theta + 1),\; b\Bigr) \ge 2a + 1,$$
     uniquely minimized at $\theta^* = \frac{1}{2a}$ with value $2a + 1$. Consequently, along the **entire extremal Cúth–Kalenda boundary $b = 2a + 1$**, our 1-unconditional space $X_{a, 2a+1}^{\mathrm{unc}}$ simultaneously achieves exact Banach–Mazur distance $d(X, \ell_1(\mathbb{K})) = 2a + 1$.
   - By contrast, the authors' norm $\|\cdot\|_{a,b}$ (`eq:norm`) fails 1-unconditionality at every $(a, b) \ne (1, 1), (1, 2)$, having suppression-projection norm $\|P_1\|_{a,b} \ge \frac{b}{2a} > 1$ for all $b > 2a$ and sign-flip distortion $\frac{\|e_1 - e_2\|_{a,b}}{\|e_1 + e_2\|_{a,b}} = \frac{2a}{\max(2, b)} > 1$ for all $a > 1, b < 2a$ (reaching $2$ on $b = a \ge 2$).

2. **Theorem 2 (Complete Iff Classification of Kalenda's Condition (`eq:add`) on ALL Absolute Normalized Direct Sums $\mathbb{K} \oplus_N \ell_1(\mathbb{K})$ & Boundary Breakdown of $z_n = (1, e_n)$ at $p = \infty$):**
   - For **every** absolute normalized norm $N$ on $\mathbb{R}^2$ ($\|\cdot\|_\infty \le N \le \|\cdot\|_1$, $N(1, 0) = N(0, 1) = 1$), the direct sum $X_N = \mathbb{K} \oplus_N \ell_1(\mathbb{K})$ is both $1$-Schur (by Kalenda [Theorem 7.1]) and $1$-strong Schur.
   - Convex rigidity: $N(1, 1) = 2 \iff N \equiv \|\cdot\|_1$ identically on $\mathbb{R}^2$.
   - Uniform refutation: letting $s_* = \max\{s \ge 0 : N(s, 1) = 1\} \in [0, 1]$, the shifted witness $z_n = (1 + s_*, e_n)$ unconditionally refutes (`eq:add`) for **every** $N \ne \|\cdot\|_1$ via $y \in \{-z_{n_j}, -\frac{1+s_*}{\alpha}x, 0\}$. Hence $X_N$ satisfies Kalenda's condition (`eq:add`) **if and only if $N \equiv \|\cdot\|_1$** (extending `Proposition 3` from $1 < p < \infty$ to $p = \infty$ and all non-$\ell_p$ absolute norms).
   - At the endpoint $p = \infty$ ($s_* = 1$), the authors' witness $z_n = (1, e_n)$ **actually satisfies** (`eq:add`) identically with $x = (0, 0)$ for every $y = \sum c_k z_{n_k} \in \operatorname{span}\{z_{n_k}\}$ (since $|\sum c_k| \le \sum |c_k|$ forces $\max(|1 + \sum c_k|, 1 + \sum |c_k|) = 1 + \sum |c_k|$), explaining why shifting to $z_n = (2, e_n)$ is essential.

3. **Theorem 3 (Exact Sharp Quantitative Kalenda Defect $D_\infty(x) \ge \frac{1}{2}$ over BOTH $\mathbb{R}$ and $\mathbb{C}$ via Parallelogram Law):**
   - On $X_\infty = \mathbb{K} \oplus_\infty \ell_1(\mathbb{K})$ ($\mathbb{K} = \mathbb{R}$ or $\mathbb{C}$) with $z_n = (2, e_n)$, testing just three span vectors $y \in \{-z_{n_j}, 0, -2x\}$ unconditionally forces
     $$D_\infty(x) \ge \max(d_1, d_2, d_3) \ge \frac{1}{2} \qquad \text{for every } x = (\alpha, u) \in \mathbb{K} \oplus_\infty \ell_1(\mathbb{K}),$$
     where $d_1 = 2(L - 1)$, $d_2 = (N + L) - 2$, $d_3 = |(N + L) - M|$ with $L = \max(|2 - \alpha|, 1 + \|u\|_1)$, $N = \max(|\alpha|, \|u\|_1)$, $M = \max(|2 - 2\alpha|, 1 + 2\|u\|_1)$.
   - The complex case is closed by the exact parallelogram-law polynomial identity
     $$\Bigl(\frac{3}{2} + d_2\Bigr)^2 - \left[2\Bigl(1 + d_2 - \frac{d_1}{2}\Bigr)^2 + 2\Bigl(1 + \frac{d_1}{2}\Bigr)^2 - 4\right] = \frac{9}{4} - d_2 - (d_2 - d_1)^2 \ge \frac{3}{2} > 0$$
     on $[0, \frac{1}{2}]^2$. The constant $\frac{1}{2}$ is **exact and sharp**, attained at $\alpha = \frac{3}{4}, \|u\|_1 = \frac{1}{4}$ with $(d_1, d_2, d_3) = (\frac{1}{2}, 0, \frac{1}{2})$.

4. **Theorem 4 (Exact Quantitative Hilbertian Kalenda Defect $D_2(x) \ge \frac{10 - 6\sqrt{2}}{7}$ on $\mathbb{K} \oplus_2 \ell_1(\mathbb{K})$):**
   - On $X_2 = \mathbb{K} \oplus_2 \ell_1(\mathbb{K})$ ($\mathbb{K} = \mathbb{R}$ or $\mathbb{C}$) with $z_n = (1, e_n)$, testing $y \in \{-z_{n_j}, 0\}$ unconditionally forces
     $$D_2(x) \ge \max\bigl(2(L - 1),\; \|x\|_2 + L - \sqrt{2}\bigr) \ge \frac{10 - 6\sqrt{2}}{7} \in \Bigl(\frac{216}{1000}, \frac{217}{1000}\Bigr)$$
     for every $x = (\alpha, u)$, uniquely minimized along $u = 0, \alpha \in [0, 1]$ at $r^* = 1 - \alpha^* = \frac{9 - 4\sqrt{2}}{7}$, $L^* = \frac{12 - 3\sqrt{2}}{7}$. The proof uses zero calculus: for $0 \le r \le r^*$, $\sqrt{1 + (r^*)^2} - \sqrt{1 + r^2} = \frac{(r^*)^2 - r^2}{\sqrt{1+(r^*)^2}+\sqrt{1+r^2}} \le r^* - r$.

---

## Proof Outlines & Formal Verification Mapping

### Theorem 1
- **Lower triangle ($1 \le a \le b \le 2a$):** Since $\|u\|_1 \le \|u\|_{a,b}^{\mathrm{sym}} \le b\|u\|_1$ (`sym_renorming_two_sided_equivalence`), $\Sch(X) \le b$ and $d(X, \ell_1(\mathbb{K})) \le b$. On disjoint blocks $u_k, u_l$ with $\|u_k\|_1 \to L$, $\|u_k - u_l\|_{a,b}^{\mathrm{sym}} \le \max(2, 2a, b) L = 2a L$, so $\StrSch(X) \le a$. On $(e_n)$, $\|e_n\|_{a,b}^{\mathrm{sym}} = b$, $\|e_n - e_m\|_{a,b}^{\mathrm{sym}} = 2a$, and $\|\frac{1}{N}\sum_{k=1}^N e_{n_k}\|_{a,b}^{\mathrm{sym}} = \max(1, 2a/N, b/N) \to 1$ ($N \ge 2$), giving $\delta(e_n) = 2$, $\SubSch(X) = \StrSch(X) = a$, and on $y = (e_1, -e_1, \dots)$, $\Sch(X) = d(X, \ell_1(\mathbb{K})) = b$.
- **Upper triangle ($2a \le b \le 2a + 1$):** Putting $\|(\beta, u)\|_0 := \max(|\beta|, \|u\|_1)$ (which is $1$-Schur by Kalenda [Theorem 7.1]), `unc_renorming_two_sided_equivalence` gives $\|(\beta, u)\|_0 \le \|(\beta, u)\|_{a,b}^{\mathrm{unc}} \le b\|(\beta, u)\|_0$, hence $\Sch(X) \le b$. On disjoint blocks $(0, u_n - u_m)$, the norm is $\le 2aL$, giving $\StrSch(X) \le a$. Witnesses $(0, e_n)$ and $((1, e_1), (-1, -e_1), \dots)$ give $\SubSch(X) = \StrSch(X) = a$ and $\Sch(X) = b$ (since $\|(1, \frac{1}{N}\sum_{k=1}^N e_{n_k})\|_{a,b}^{\mathrm{unc}} = \max(1, (b-2a) + 2a/N) \to 1$).
- **Optimal diagonal scaling:** `optimal_diagonal_scaling_exact_2a_plus_1` proves $\|(\beta, u)\|_{a,b}^{\mathrm{unc}} \le 2a(\frac{1}{2a}|\beta| + \|u\|_1) \le (2a + 1)\|(\beta, u)\|_{a,b}^{\mathrm{unc}}$, and `minimax_scaling_theta_star_optimal` proves $\max(1 + 1/\theta, 2a(\theta + 1)) \ge 2a + 1$ for every $\theta > 0$.

### Theorem 2
- **Convex rigidity (`absolute_norm_l1_rigidity`):** For $s \ge t \ge 0$, $(1, 1) = \frac{1}{s}(s, t) + (0, 1 - t/s)$, so $N(1, 1) = 2 \implies 2s \le N(s, t) + (s - t) \implies N(s, t) \ge s + t$, forcing $N \equiv \|\cdot\|_1$.
- **Uniform refutation:** With $s_* = \max\{s \ge 0 : N(s, 1) = 1\} \in [0, 1]$ and $z_n = (1 + s_*, e_n)$: $y = -z_{n_j}$ forces $L = N(|1 + s_* - \alpha|, 1 + \|u\|_1) = 1$, hence $u = 0$ and $|1 + s_* - \alpha| \le s_*$, so $|\alpha| \ge 1 > 0$. Taking $y = -\frac{1 + s_*}{\alpha}x = (-(1 + s_*), 0) \in \operatorname{span}\{x\}$ forces $1 = |\alpha - (1 + s_*)| + 1 \implies \alpha = 1 + s_*$. Finally $y = 0$ forces $N(1 + s_*, 1) = 2 + s_*$, contradicting $N(1 + s_*, 1) \le N(1, 0) + N(s_*, 1) = 2 < 2 + s_*$ when $s_* > 0$ and contradicting $N \ne \|\cdot\|_1$ when $s_* = 0$.
- **Endpoint audit (`p_infty_authors_witness_satisfies_add`):** At $p = \infty$, $z_n = (1, e_n)$ satisfies (`eq:add`) for all $y \in \operatorname{span}\{z_{n_k}\}$ with $x = (0, 0)$.

### Theorems 3 & 4
- **Theorem 3:** Formalized across `complex_parallelogram_defect_identity`, `complex_parallelogram_defect_positive` (exact margin $\ge 96/64 = 3/2 > 0$ on $[0, 1/2]^2$), and `d_infty_case1_sharp_half`. Verified in Python across `121` polynomial-grid points and `765` complex $(\operatorname{Re}\alpha, \operatorname{Im}\alpha, U)$ samples, plus exact extremizer $(\frac{3}{4}, \frac{1}{4})$.
- **Theorem 4:** Exact $\mathbb{Q}(\sqrt{2})$ identities and bracket $\frac{216}{1000} < \frac{10 - 6\sqrt{2}}{7} < \frac{217}{1000}$ certified with **0 axioms** in `hilbertian_defect_exact_qsqrt2_cert` and checked across `231` rational monotonicity pairs in Python.

---

## Reproduction

```bash
python contributions/2026-12-01_quantitative-schur-unconditional-renormings-kalenda-iff-and-exact-defects/src/verify_quantitative_schur_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_quantitative-schur-unconditional-renormings-kalenda-iff-and-exact-defects/lean/QuantitativeSchurSharp.lean
```
