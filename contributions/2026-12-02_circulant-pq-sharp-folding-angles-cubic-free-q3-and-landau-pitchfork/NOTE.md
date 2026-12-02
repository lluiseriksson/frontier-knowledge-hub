# Exact Folding Sector Angles $B_{\max}(q)$, Cubic-Free $(3/2, 3)$ Bifurcation, and Landau Pitchfork Curvature for $2\times 2$ Circulant $(p,q)$-Norms

**Target preprint:** Di Wu, *The $(p,q)$ Norm of $2\times 2$ Circulant Matrices II: Non-Fourier Extremals* ([arXiv:2611.41727](https://arxiv.org/abs/2611.41727)).
**Author:** Lluis Eriksson (`editor@airr.science`).
**Verification:** Pure-$\mathbb{Q}$ stdlib Python verifier ([`verify_circulant_pq_sharp.py`](src/verify_circulant_pq_sharp.py), AST `0/0/0`) and zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization ([`CirculantPQSharp.lean`](lean/CirculantPQSharp.lean), `7/7` theorems, `0 sorry`, `0 warnings`).

---

## 1. Executive Summary

Di Wu ([arXiv:2611.41727](https://arxiv.org/abs/2611.41727), Theorems 1.4, 6.1, 6.2) classified the stationary points of the $(p, q)$ operator norm of $2 \times 2$ complex circulant matrices outside the Weissler region, proving that for $1 < p < 2 < q < \infty$ there are at most three stationary points, governed by the exchange-curvature threshold $R_Q(2d) > Q\frac{A+B}{A-B}$ ($Q = \frac{q}{q-2}$, $A = \frac{1+s^2}{2s}$, $B = \cos\phi$, $R_Q(t) = \frac{\sinh(Qt)}{\sinh t}$), and gave explicit norm formulas at $(4/3, 4)$ and $(3/2, 3)$.

We establish four exact analytical and algebraic strengthenings:

1. **Exact Sharp Folding Angle $B_{\max}(q)$ & Universal No-Folding Sector Theorem:**
   In the unitary limit $A \to 1^+$ ($s \to 1^-$), eliminating $B$ between Di Wu's diagonal-point equation and exchange-curvature equality yields the exact 1D equation
   $$\coth(Q d_*) \coth(d_*) = Q, \qquad \frac{1 + B_{\max}(Q)}{1 - B_{\max}(Q)} = \frac{\sinh^2(Q d_*)}{\cosh^2(d_*)} \qquad \left(Q = \frac{q}{q - 2} > 1\right).$$
   This yields exact closed algebraic values at integer $Q$ and the universal sharp limit as $q \to 2^+$ ($Q \to \infty$):
   - **$q = 4$ ($Q = 2$):** $t_* = \sinh^2 d_* = \frac{1}{2}$, $\mathbf{B_{\max}(2) = \frac{1}{3}}$ ($\phi_{\min}(4) = \arccos(1/3) \approx 70.529^\circ$).
   - **$q = 3$ ($Q = 3$):** $8 t_*^2 + 4 t_* - 1 = 0$, $t_* = \frac{\sqrt{3} - 1}{4}$, $\mathbf{B_{\max}(3) = \frac{\sqrt{3} - 1}{2} \in (0.366025, 0.366026)}$ ($\phi_{\min}(3) \approx 68.529^\circ$).
   - **$q = 8/3$ ($Q = 4$):** $24 t_*^2 + 8 t_* - 1 = 0$, $t_* = \frac{\sqrt{10} - 2}{12}$, $\mathbf{B_{\max}(4) = \frac{1 + 10\sqrt{10}}{55 + 10\sqrt{10}} \in (0.376607, 0.376608)}$ ($\phi_{\min}(8/3) \approx 67.877^\circ$).
   - **$q \to 2^+$ ($Q \to \infty$):** $Q d_* \to c_*$, the unique positive root of $c_* = \coth(c_*)$ ($c_* \in (1.199678, 1.199679)$, the Laplace limit constant), yielding the **universal sharp no-folding threshold**:
     $$\mathbf{B_{\max}(\infty) = \frac{2 - c_*^2}{c_*^2} \in (0.389632, 0.389634)} \qquad (\phi_{\min}(\infty) \approx 67.068^\circ).$$
   For every $2\times 2$ circulant matrix with $\cos\phi \ge B_{\max}(\infty)$ ($\phi \le 67.068^\circ$), **no** folding interval exists for any $1 < p < 2 < q < \infty$: every non-Fourier extremal is the unique stationary point. (At the opposite limit $q \to \infty$ / $Q \to 1^+$, $B_{\max}(1^+) = 0$.)

2. **Cubic-Free Exact Bifurcation Criterion for $(p, q) = (3/2, 3)$ (Upgrading Theorem 6.2):**
   Di Wu's Theorem 6.2 tests folding at $(3/2, 3)$ by first solving the cubic $(3 + 4t)^2[A^2 - 1 + (A^2 - B^2)t] = (A + B)^2(1 + t)$ and then checking $R_3(2d) > 3\frac{A+B}{A-B}$. Because $R_3(2d) = 4(1 + 2t)^2 - 1$ solves in one square root to $t_c = \frac{1}{2}\bigl(\sqrt{\frac{2A + B}{2(A - B)}} - 1\bigr)$ and the cubic residual is strictly increasing on $t > 0$, folding holds **if and only if**
   $$(3 + 4t_c)^2\bigl[A^2 - 1 + (A^2 - B^2)t_c\bigr] < (A + B)^2(1 + t_c).$$
   Verified in pure $\mathbb{Q}$ on Di Wu's Section 5.6 benchmark $\omega = \frac{2353}{50727} + \frac{15200}{16909}i$ (folding certified) and at $A = 1.00001$ bracketing $B_{\max}(3) \in (0.365, 0.367)$.

3. **Exact Landau Mean-Field Pitchfork Identity at $J_4 = 4$ for $(p, q) = (4/3, 4)$ (Theorem 6.1):**
   We prove the exact algebraic perfect-square identity
   $$\frac{2}{2 - A^2 - B^2} - \left(\frac{A + B}{1 - (A - B)^2/4}\right)^2 = \frac{2\,(4 - J_4)^2}{(2 - A^2 - B^2)\bigl(4 - (A - B)^2\bigr)^2}, \qquad J_4 = 3A^2 + 2AB + 3B^2.$$
   This establishes in one line: (i) strict dominance of the two-peak branch whenever feasible ($J_4 \ne 4$), (ii) exact $C^1$ continuity of $N_{4/3,4}(\omega)^2$ across $J_4 = 4$, and (iii) the exact second-order Landau curvature jump $\Delta \partial_{J_4}^2 (L_4^2)\big|_{J_4 = 4} = \frac{2}{(A + B)^6}$ (since $(2 - A^2 - B^2)(4 - (A - B)^2)^2 = 2(A + B)^6$ on $J_4 = 4$, verified on the exact rational boundary point $(A, B) = (37/33, 1/11)$!).

4. **Pure-Imaginary Universal Folding Theorem ($B = 0$):**
   On the imaginary axis $\omega = i s$ ($B = 0$, $A = \frac{1+s^2}{2s}$), the exact difference-of-squares identity $q^2(1 - s^2)^2 - (q - 2)^2(1 + s^2)^2 = 4(1 - (q - 1)s^2)((q - 1) - s^2)$ proves $Q\sqrt{A^2 - 1} < A \iff s^2 > \frac{1}{q - 1}$ (matching Weissler's boundary exactly), and since $R_Q(2d) > Q = Q\frac{A+0}{A-0}$ for every $d > 0$, folding holds across the **entire** non-Weissler imaginary segment $s \in (\frac{1}{\sqrt{q-1}}, 1)$ for every $q > 2$.

---

## 2. Lean 4.36.0 Formalization & Python Verification Summary

- **`CirculantPQSharp.lean`** (`7/7` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):
  - `landau_pitchfork_perfect_square_int`, `landau_j4_curvature_denominator_int`, `bmax_q2_exact_identity`, `bmax_q3_quadratic_reduction`, `bmax_q4_quadratic_reduction`, `a_gt_one_monotone_factorization`, `imaginary_axis_weissler_equiv`.
- **`verify_circulant_pq_sharp.py`** (`AST 0/0/0`, pure $\mathbb{Q}$, `OVERALL: ALL PASS`):
  - Certifies $B_{\max}(2) = 1/3 < B_{\max}(3) = \frac{\sqrt{3}-1}{2} < B_{\max}(4) = \frac{1+10\sqrt{10}}{55+10\sqrt{10}} < B_{\max}(\infty) = \frac{2 - c_*^2}{c_*^2} \in (0.389632, 0.389634)$, the cubic-free $(3/2, 3)$ test on Section 5.6's $\omega$, the Landau identity + rational $J_4 = 4$ point $(37/33, 1/11)$, and $B = 0$ universal folding.
