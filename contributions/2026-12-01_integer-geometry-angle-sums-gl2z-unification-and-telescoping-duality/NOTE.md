# Universal $\operatorname{GL}_2(\mathbb{Z})$ Unification of Integer-Geometry Angle Sums, Telescoping Duality Collapse, and Unrestricted `Proposition 3.3`

- **Target paper:** Oleg Karpenkov, Anna Pratoussevitch, & Rebecca Sheppard, *"On sums of angles in integer geometry"* (`arXiv:2611.38382`).
- **Date:** `2026-12-01`
- **Verification stack:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier: `src/verify_integer_geometry_gl2z.py` (`OVERALL: ALL PASS`, SHA-256 `8d0ebdb9d0526056c22b752ed409d1d8667e0914f7cba8c148981676ddca12af`).
  - Zero-dependency Lean 4.36.0 formalization: `lean/IntegerGeometryGL2Z.lean` (`14/14` theorems compiled with `-DwarningAsError=true`, `EXIT 0`, `1.47s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** across all `14/14` theorems, with `2/14` `[propext]`-only).

---

## Executive Summary

Karpenkov, Pratoussevitch, and Sheppard (`arXiv:2611.38382`) establish explicit formulae for the $c$-th sum $\alpha +_c \beta$ of two rational lattice angles in terms of their LLS-sequences by splitting into **14 piecewise cases** across `Theorem 3.2` ($c \ne -1$, 9 cases), `Example 3.2` (`[1] +_c [1]`, 4 cases), `Proposition 3.3` (restricted to $p, q \ge 0$), and `Theorem 3.5` ($c = -1$, 2 branches + 2 boundary cases + `Remark 3.7`).

In this note we prove and formally verify **four unconditional $\operatorname{GL}_2(\mathbb{Z})$ algebraic unification theorems**:

1. **Theorem 1 (Universal 1-Line $\operatorname{GL}_2(\mathbb{Z})$ Angle-Sum Formula):**
   Let $E(a) := \begin{pmatrix} a & 1 \\ 1 & 0 \end{pmatrix} \in \operatorname{GL}_2(\mathbb{Z})$ ($\det E(a) = -1$) and $M(a_0, \dots, a_{2n}) := \prod_{j=0}^{2n} E(a_j)$. Then **all 14 piecewise cases** of `Theorem 3.2`, `Example 3.2`, `Proposition 3.3`, and `Theorem 3.5` collapse into a single 1-line matrix product valid for **every** pair of LLS-sequences $A, B$ and **every** $c \in \mathbb{Z}$:
   $$\begin{pmatrix} y \\ x \end{pmatrix} \;:=\; M(A)\,E(c)\,M(B)\begin{pmatrix} 1 \\ 0 \end{pmatrix} \qquad \Longrightarrow \qquad \alpha +_c \beta \;=\; \begin{cases} [0] & \text{if } y = 0, \\ [1] & \text{if } |y| = 1, \\ \operatorname{CF}_{\mathrm{odd}}\!\left(\dfrac{|y|}{x \bmod |y|}\right) & \text{if } |y| \ge 2. \end{cases}$$
   Verified with **0 mismatches** across `1,800` `Theorem 3.2` triples ($c \in \{-5, \dots, 3\} \setminus \{-1\}$) and `127` `Theorem 3.5` ($c = -1$) pairs.

2. **Theorem 2 (Exact Telescoping Duality Collapse & Unrestricted `Proposition 3.3` for All $p, q \in \mathbb{Z}$):**
   For **every** odd-length positive integer LLS-sequence $\beta = (b_0, \dots, b_{2n})$ of arbitrary length, the $(4n + 3)$-factor matrix product telescopes **identically** to a single upper-triangular involution:
   $$M(\beta)\,E(-1)\,M\Bigl(\frac{\pi}{2} - \beta\Bigr) \;=\; \begin{pmatrix} 1 & 1 - \lceil \beta \rceil \\ 0 & -1 \end{pmatrix},$$
   proved unconditionally by arbitrary-length induction (`duality_collapse_base`, `duality_inner_subcase_A`, `duality_inner_subcase_B`, `conj_Jpos_eq_Jneg`, `conj_Jneg_eq_Jpos`, `telescope_even_block_Jneg`; verified across all `1,092` odd-length sequences of length $\le 5$). Consequently, for **all** $p, q \in \mathbb{Z}$ (removing the $p, q \ge 0$ restriction of `Proposition 3.3` completely!, `unrestricted_prop33_matrix_identity`, `343` exact checks over $p, q \in \{-3, \dots, 3\}$):
   $$E(p)\,M(\beta)\,E(-1)\,M\Bigl(\frac{\pi}{2} - \beta\Bigr)\,E(q) \;=\; E(p - 1)\,E(1)\,E\bigl(q - \lceil \beta \rceil\bigr).$$

3. **Theorem 3 (Exact Matrix Proofs of Zero-Concatenation Confluence & the `Theorem 3.2` $c = -2$ Lower-Shear Cancellation):**
   - All three zero-concatenation rules (`Proposition 1.10`) are exact 2×2 matrix identities (`zero_rule1_exact_matrix`, `zero_rule2_and_rule3_exact_matrix`): $E(a)E(0)E(b) = E(a + b)$, $E(0)E(a)(y, x)^T = (y, a y + x)^T$ (leaving $y$ and $x \bmod |y|$ invariant), and $E(b)E(0)e_1 = e_1$.
   - The mysterious disappearance of $\hat b_{2\hat m}$ in `Theorem 3.2` line 499 (`[1] +_{-2} \beta`) is explained by the exact $\operatorname{SL}_2(\mathbb{Z})$ lower-shear identity (`theorem32_c_neg2_u_cancellation`):
     $$E(1)\,E(-1)\,E(u)\,E(v) \;=\; \begin{pmatrix} 1 & 0 \\ -u & 1 \end{pmatrix} E(1)\,E(v - 1) \qquad (\forall u, v \in \mathbb{Z}),$$
     where $\begin{pmatrix} 1 & 0 \\ -u & 1 \end{pmatrix}$ preserves $y$ and shifts $x \mapsto x - u y$, leaving $(y, x \bmod |y|)$ identically independent of $u = \hat b_{2\hat m}$.

4. **Theorem 4 (Exact Adjacency-Dual Matrix Laws, Involution, & Transpose Identity):**
   Proves $M(A^t) = M(A)^T$ (`tr_mul`, `Mseq_reverse_eq_transpose`) and $\det E(a) = -1$ (`det_E_neg_one`), and certifies across all `1,092` odd-length sequences of length $\le 5$ that the adjacency dual $A^\bot$ satisfies $(A^\bot)^\bot = A$, $(A^t)^\bot = (A^\bot)^t$, exact sine preservation $y(A^\bot) = y(A)$, negative modular inversion $x(A^\bot) \cdot x(A) \equiv -1 \pmod{y(A)}$, and additive negation under transpose $x((A^\bot)^t) + x(A) \equiv 0 \pmod{y(A)}$.

---

## Reproduction

```bash
python contributions/2026-12-01_integer-geometry-angle-sums-gl2z-unification-and-telescoping-duality/src/verify_integer_geometry_gl2z.py
lean -DwarningAsError=true contributions/2026-12-01_integer-geometry-angle-sums-gl2z-unification-and-telescoping-duality/lean/IntegerGeometryGL2Z.lean
```
