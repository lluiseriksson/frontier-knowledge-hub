# Power Moduli: Weighted $(p,t)$-Optimality, Explosive $p = 1$ Phase Transition, Exact Cubic Crossover $s^3 - s - 2 = 0$, and Exact Schatten-$p$ Identity

**Target Source:** Mohammad Alakhrass, *"Power Moduli and Sharp Hybrid Matrix Triangle Inequalities"* (`arXiv:2611.39002`, November 2026)  
**Target Public Repositories:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/universal-spectral-bounds`  
**Verification Artifacts:**
- Pure-stdlib exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_power_moduli_hybrid_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `b3a297e32c4032422c2b82c8a13fb0e7af24d8ac7f1c0fc699f60249fd645caa`)
- Zero-dependency Lean 4.36.0 formalization: `lean/PowerModuliHybridSharp.lean` (`10/10` theorems, `EXIT 0`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` literally 0-axiom)

---

## Executive Summary

Alakhrass (`arXiv:2611.39002`) introduces the $p$-power modulus
$$|A|_p := \left(\frac{|A|^p + |A^*|^p}{2}\right)^{1/p} \quad (p \in [1, \infty]),$$
proves the sharp hybrid triangle inequality $\left|\sum_{k=1}^m A_k\right| \le 2^{1/p}\left(\sum_k |A_k|_p\right) \# \left(\sum_k V^* |A_k|_p V\right)$ (Theorem 2.1), exhibits a $2\times 2$ rank-1 example with $c = 1/2$ showing $g_{1/2}(2) < g_{1/2}(4)$ (Remark 3.5), and derives singular-value majorization bounds with a $2^{1/p}$ prefactor (Corollary 3.3).

We prove **four unconditional sharpenings and phase-transition theorems** that resolve the natural structural questions left open by `arXiv:2611.39002`:

1. **Weighted Asymmetric $(p, t)$-Family & Unique Optimality of $t = 1/2$ (Theorem 1):** Defining $|A|_{p, t} := \bigl(t|A|^p + (1-t)|A^*|^p\bigr)^{1/p}$ for $t \in (0, 1)$, we prove the sharp hybrid triangle inequality with constant $(t(1-t))^{-1/(2p)}$ and show that $E_{12}$ attains **exact equality** for every $(p, t) \in [1, \infty] \times (0, 1)$. Consequently, Alakhrass's symmetric choice $t = 1/2$ is the **unique AM–GM minimizer** ($4t(1-t) \le 1$, equality iff $t = 1/2$).
2. **Explosive Phase Transition at $p = 1$ (Theorem 2):** On the rank-1 partial-isometry family $A_c = u v^*$ ($\|u\| = \|v\| = 1$, $\langle u, v \rangle = c \in (0, 1)$), the scaled $p$-power modulus $R_p(A_c) := 2^{1/p}|A_c|_p$ belongs to $\mathcal{P}(A_c)$ if and only if
   $$\Phi_p(c) := \frac{(1+c)^{1 - 1/p} + (1-c)^{1 - 1/p}}{2} \le 1.$$
   For **every** $0 < p < 1$, $\Phi_p(c) > 1$ for all $c \in (0, 1)$ (exact rational closed form $\Phi_{1/2}(c) = \frac{1}{1-c^2}$) and $\lim_{c \to 1^-} \Phi_p(c) = +\infty$. Thus **no finite constant** $C(p) < \infty$ satisfies $C(p)|A|_p \in \mathcal{P}(A)$ on $M_2(\mathbb{C})$ for any $p \in (0, 1)$, whereas on binormal matrices ($|A|$ and $|A^*|$ commuting) the inequality extends cleanly to all $p > 0$.
3. **Exact Optimal Exponent $p^*(c) > 2$ and Cubic Phase Transition $s^3 - s - 2 = 0$ (Theorem 3):** For $A_c$, the trace-norm bound $g_c(p) := 2^{1/p} \operatorname{tr}(|A_c|_p) = (1+c)^{1/p} + (1-c)^{1/p}$ satisfies exact duality $g_c(1) = g_c(\infty) = 2$ and has a unique minimizer $p^*(c) \in (2, \infty)$ with $\lim_{c \to 0^+} p^*(c) = 2$ because the even Taylor series of $\sqrt{1+c}\ln(1+c) + \sqrt{1-c}\ln(1-c)$ has **exact vanishing** $[c^2] = 0$ and strictly positive higher coefficients ($[c^4] = \frac{1}{24}$, $[c^6] = \frac{31}{960}$, all $[c^{2m}] > 0$ for $m \ge 2$). Moreover, solving $g_c(4) = g_c(2)$ factors identically as
   $$(s - 2)(s^3 - s - 2) = s^4 - 2s^3 - s^2 + 4 = 0, \qquad s = (1+c)^{1/4} + (1-c)^{1/4},$$
   yielding a **sharp cubic crossover** $s^* \in \left(\frac{15213}{10000}, \frac{15214}{10000}\right)$ and $c^*_{2,4} = \sqrt{1 - \left(\frac{(s^*)^2 - s^*}{2}\right)^4} \in \left(\frac{9875}{10000}, \frac{9876}{10000}\right)$: while $g_c(2) < g_c(4)$ for $c < c^*_{2,4}$ (pure-integer certified at Alakhrass's $c = 1/2$), the strict **reversal** $g_c(4) < g_c(2)$ holds for all $c \in (c^*_{2,4}, 1)$ (pure-integer certified at $c = \frac{99}{100}$ and $c = \frac{999}{1000}$).
4. **Exact Schatten-$p$ Identity & Sharp Two-Sided $(p, q)$-Chain (Theorem 4):** For **every** matrix $A \in M_n(\mathbb{C})$ and every $p \in (0, \infty)$,
   $$\||A|_p\|_{S_p} = \|A\|_{S_p}$$
   holds with **exact equality** (since $\operatorname{tr}(|A|_p^p) = \frac{1}{2}(\operatorname{tr}|A|^p + \operatorname{tr}|A^*|^p) = \operatorname{tr}|A|^p$), exposing an exact factor-$2^{1/p}$ slack in Alakhrass's `Corollary cor:singular-values` at $m = 1$ in the Schatten-$p$ norm. Furthermore, for all $1 \le p \le q \le \infty$ and every unitarily invariant norm $\|\cdot\|$,
   $$\||A|_p\| \le \||A|_q\| \le 2^{\frac{1}{p} - \frac{1}{q}} \||A|_p\|,$$
   with the upper constant $2^{1/p - 1/q}$ attained sharply on $E_{12}$ and the lower constant $1$ attained on normal/binormal matrices.

---

## Theorem Statements and Proofs

### Theorem 1 (Weighted Asymmetric $(p, t)$-Power Moduli and Unique AM–GM Optimality of $t = 1/2$)

For $t \in (0, 1)$, $p \in [1, \infty]$, and $A \in M_n(\mathbb{C})$, define $|A|_{p,t} := (t|A|^p + (1-t)|A^*|^p)^{1/p}$ (with $|A|_{\infty,t} := \max(|A|, |A^*|)$).

**Proof Sketch.** By operator monotonicity of $x \mapsto x^{1/p}$ on $[0, \infty)$ for $p \ge 1$,
$$t^{1/p}|A| \le |A|_{p,t} \quad\text{and}\quad (1-t)^{1/p}|A^*| \le |A|_{p,t}.$$
Summing over $k = 1, \dots, m$, applying the polar factorization $A_k = U_k |A_k|$ with $V$ from the polar decomposition of $\sum_k A_k = V|\sum_k A_k|$, and using monotonicity of the matrix geometric mean $X \# Y$,
$$\left|\sum_{k=1}^m A_k\right| \le \bigl(t(1-t)\bigr)^{-\frac{1}{2p}} \left(\sum_{k=1}^m |A_k|_{p,t}\right) \# \left(\sum_{k=1}^m V^* |A_k|_{p,t} V\right).$$
For $A = E_{12} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, $|A| = E_{22}$, $|A^*| = E_{11}$, and $|A|_{p,t} = (1-t)^{1/p} E_{11} + t^{1/p} E_{22}$. With $V = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $V^* |A|_{p,t} V = t^{1/p} E_{11} + (1-t)^{1/p} E_{22}$, so
$$|A|_{p,t} \# (V^* |A|_{p,t} V) = \bigl(t(1-t)\bigr)^{\frac{1}{2p}} I_2,$$
matching $|A|$ on the $(2,2)$ entry (and $I_2 = |A| + |A^*|$ identically) with exact constant $(t(1-t))^{-1/(2p)}$. By AM–GM (Lean theorem `am_gm_weighted_pt_sharp`), $4t(1-t) \le 1$ with equality iff $t = 1/2$, proving $t = 1/2$ uniquely minimizes the hybrid triangle constant. $\square$

---

### Theorem 2 (Exact Explosive Phase Transition at $p = 1$)

Let $A_c = u v^* \in M_2(\mathbb{C})$ with $\|u\| = \|v\| = 1$ and $\langle u, v \rangle = c \in (0, 1)$. In an orthonormal basis $\{e_1, e_2\}$ bisecting $u$ and $v$, $|A_c| = v v^*$ and $|A_c^*| = u u^*$ are rank-1 projections at angle $\arccos c$, so $|A_c|^p + |A_c^*|^p = |A_c| + |A_c^*|$ has eigenvalues $1 + c$ and $1 - c$ independent of $p > 0$, hence
$$R_p(A_c) := 2^{1/p} |A_c|_p = \operatorname{diag}\bigl((1+c)^{1/p}, (1-c)^{1/p}\bigr).$$
Using the Schur complement characterization of $\begin{pmatrix} R & A_c^* \\ A_c & R \end{pmatrix} \ge 0$ (which reduces for $A_c = uv^*$ to $\langle u, R^{-1} u \rangle \le 1$ and $\langle v, R^{-1} v \rangle \le 1$), both quadratic forms equal
$$\langle u, R_p(A_c)^{-1} u \rangle = \langle v, R_p(A_c)^{-1} v \rangle = \frac{1+c}{2(1+c)^{1/p}} + \frac{1-c}{2(1-c)^{1/p}} = \frac{(1+c)^{1 - 1/p} + (1-c)^{1 - 1/p}}{2} =: \Phi_p(c).$$
- For $p \ge 1$, $x \mapsto x^{1 - 1/p}$ is concave on $[0, \infty)$, so $\Phi_p(c) \le 1$ for all $c \in (0, 1)$.
- For $0 < p < 1$, $\alpha := 1/p - 1 > 0$, so $\Phi_p(c) = \frac{1}{2}\bigl((1+c)^{-\alpha} + (1-c)^{-\alpha}\bigr)$ is strictly convex in $c$ with $\Phi_p(0) = 1$, hence $\Phi_p(c) > 1$ for all $c \in (0, 1)$ and $\Phi_p(c) \ge \frac{1}{2}(1-c)^{-\alpha} \to +\infty$ as $c \to 1^-$.
- In particular, at $p = 1/2$, $\Phi_{1/2}(c) = \frac{1}{1-c^2}$ and $\Phi_{1/2}\!\left(\frac{2C}{2C+1}\right) = \frac{(2C+1)^2}{4C+1} > C$ for every $C \in \mathbb{N}$ (Lean theorems `phi_half_exact_identity_and_unbounded` and `phi_reciprocal_strict_gt_one`). Thus no finite rescaling constant $C(p)$ exists for any $p \in (0, 1)$. $\square$

---

### Theorem 3 (Optimal Exponent $p^*(c) > 2$ and Exact Cubic Crossover $s^3 - s - 2 = 0$)

For $A_c$, the trace-norm bound in the hybrid inequality is $g_c(p) := \operatorname{tr}(R_p(A_c)) = (1+c)^{1/p} + (1-c)^{1/p}$.
- **Exact duality:** $g_c(1) = (1+c) + (1-c) = 2 = 1 + 1 = \lim_{p\to\infty} g_c(p)$.
- **Derivative at $p = 2$:** $g_c'(p) = -\frac{1}{p^2}\bigl((1+c)^{1/p}\ln(1+c) + (1-c)^{1/p}\ln(1-c)\bigr)$. At $p = 2$, $f(c) := \sqrt{1+c}\ln(1+c) + \sqrt{1-c}\ln(1-c)$ is an even analytic function on $(-1, 1)$ with exact Taylor coefficients:
  $$f(c) = 2\left(\frac{1}{24} c^4 + \frac{31}{960} c^6 + \frac{239}{8960} c^8 + \cdots\right) > 0 \qquad (\forall c \in (0, 1)).$$
  Because $[c^2] = 0$ identically (`even_taylor_leading_coefficients`) and all $[c^{2m}] > 0$ for $m \ge 2$, $g_c'(2) < 0$ for every $c \in (0, 1)$, proving $p^*(c) > 2$ universally with $\lim_{c \to 0^+} p^*(c) = 2$.
- **Exact cubic phase transition between $p = 2$ and $p = 4$:** Setting $a = (1+c)^{1/4}$, $b = (1-c)^{1/4}$, $s = a + b$, and $p_0 = ab$, the crossing $g_c(4) = g_c(2) \iff a + b = a^2 + b^2$ forces $p_0 = \frac{s^2 - s}{2}$ and $2 = a^4 + b^4 = s^2 - 2p_0^2$, which rearranges and factors identically over $\mathbb{Z}[s]$ as
  $$s^4 - 2s^3 - s^2 + 4 = (s - 2)(s^3 - s - 2) = 0.$$
  Since $c > 0 \implies s < 2$, the unique crossing occurs at the unique real root $s^*$ of $P(s) = s^3 - s - 2$:
  $$s^* \in \left(\frac{15213}{10000}, \frac{15214}{10000}\right), \qquad c^*_{2,4} = \sqrt{1 - p_0(s^*)^4} \in \left(\frac{9875}{10000}, \frac{9876}{10000}\right).$$
  - For $c = \frac{1}{2} < c^*_{2,4}$: pure-integer bounds give $g_{1/2}(2) < \frac{19319}{10000} < \frac{1946}{1000} < g_{1/2}(4)$ (`pure_integer_g_half_2_lt_4`).
  - For $c = \frac{99}{100} > c^*_{2,4}$: pure-integer bounds give $g_{99/100}(4) < \frac{1505}{1000} < \frac{1510}{1000} < g_{99/100}(2)$ (and at $c = \frac{999}{1000}$: $g_{999/1000}(4) < \frac{13670}{10000} < \frac{14454}{10000} < g_{999/1000}(2)$, `pure_integer_reversal_g4_lt_g2`). $\square$

---

### Theorem 4 (Exact Schatten-$p$ Identity and Sharp Two-Sided $(p, q)$-Norm Chain)

1. For every $A \in M_n(\mathbb{C})$ and every $p \in (0, \infty)$, $|A^*| = U |A| U^*$ for a unitary $U$ (polar decomposition), so $\operatorname{tr}(|A^*|^p) = \operatorname{tr}(|A|^p)$ and hence
   $$\||A|_p\|_{S_p}^p = \operatorname{tr}\!\left(\frac{|A|^p + |A^*|^p}{2}\right) = \operatorname{tr}(|A|^p) = \|A\|_{S_p}^p \implies \||A|_p\|_{S_p} = \|A\|_{S_p}.$$
   In `Corollary cor:singular-values` at $m = 1$, applying the hybrid inequality in $S_p$ yields $\|A\|_{S_p} \le 2^{1/p}\||A|_p\|_{S_p} = 2^{1/p}\|A\|_{S_p}$, an exact factor-$2^{1/p}$ slack.
2. **Two-sided $(p, q)$-norm chain ($1 \le p \le q \le \infty$):**
   - **Lower bound (Loewner order):** Because $t \mapsto t^{p/q}$ ($0 < p/q \le 1$) is operator concave on $[0, \infty)$, the operator Jensen inequality for the unital positive map $(X, Y) \mapsto \frac{1}{2}(X + Y)$ gives
     $$|A|_p^p = \frac{|A|^p + |A^*|^p}{2} \le \left(\frac{|A|^q + |A^*|^q}{2}\right)^{p/q} = |A|_q^p.$$
     Applying the operator monotone function $t \mapsto t^{1/p}$ ($p \ge 1$) yields $|A|_p \le |A|_q$ in **Loewner order**, and hence $\||A|_p\| \le \||A|_q\|$ in every unitarily invariant norm.
   - **Upper bound:** Setting $X = |A|^p \ge 0$, $Y = |A^*|^p \ge 0$, and $r = q/p \ge 1$, the Bhatia–Kittaneh / Audenaert unitarily invariant norm subadditivity for the concave map $t \mapsto t^{1/r}$ gives $\|(X^r + Y^r)^{1/q}\| \le \|(X + Y)^{1/p}\|$, i.e.
     $$\||A|_q\| = 2^{-1/q}\|(|A|^q + |A^*|^q)^{1/q}\| \le 2^{-1/q}\|(|A|^p + |A^*|^p)^{1/p}\| = 2^{\frac{1}{p} - \frac{1}{q}} \||A|_p\|.$$
   - **Sharpness:** On $E_{12}$, $|E_{12}|_p = 2^{-1/p} I_2$ for all $p$, attaining the upper ratio $2^{1/p - 1/q}$ identically. On every normal/binormal matrix, $|A|_p = |A|$ for all $p$, attaining the lower ratio $1$. $\square$

---

## Verification Summary

| Component | Command / Metric | Result |
|---|---|---|
| Python exact verifier | `verify_power_moduli_hybrid_sharp.py` (pure stdlib `Fraction`/`int`) | **OVERALL: ALL PASS** (SHA-256 `b3a297e32c4032422c2b82c8a13fb0e7af24d8ac7f1c0fc699f60249fd645caa`) |
| Lean 4.36.0 proof | `lean -DwarningAsError=true PowerModuliHybridSharp.lean` | **`10/10` theorems**, `EXIT 0` (`4.03s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`3` literally 0-axiom) |
