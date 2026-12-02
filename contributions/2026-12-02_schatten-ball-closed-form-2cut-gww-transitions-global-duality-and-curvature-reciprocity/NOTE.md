# Closed-Form 1-Cut/2-Cut Difference Rate Functions, Third-Order Gross–Witten–Wadia Transitions, Global Intersection Duality, and Universal Curvature Reciprocity for Schatten Balls

**Target preprint:** Siyu Wang & Qiang Zeng, *Volume asymptotics of Schatten ball intersection and difference*, [`arXiv:2611.41258`](https://arxiv.org/abs/2611.41258).  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Licenses:** MIT (`verify_schatten_ball_sharp.py`, `SchattenBallSharp.lean`), CC-BY-4.0 (`NOTE.md`).

---

## Executive Summary

Wang & Zeng establish high-dimensional large-deviation rate functions for Schatten ball intersections ($\mathcal{I}_{p,q}(r)$, `Theorem 1.1`) and differences ($\Phi_{p,q}(r)$, `Theorem 1.2`), leaving the $p > q$ difference rate function `(1.11)` solely as an unsolved variational problem involving multi-cut equilibrium measures and leaving the intersection scale parameter $a_{p,q}(r)$ implicit in `(1.8)`. We establish four exact structural closures:

1. **Exact Closed-Form 1-Cut & 2-Cut Solution of `(1.11)` for $(p, q) = (\infty, 2)$ and Third-Order GWW Transition:**
   - For $r \in [\frac{1}{\sqrt{2}}, 1)$ ($u := r^2 \in [\frac{1}{2}, 1)$), the constrained free-entropy problem `(1.11)` is solved globally in elementary form:
     $$\Phi_{\infty, 2}(r) = \begin{cases} \frac{1}{2}(2 r^2 - 1)^2, & \frac{1}{2} \le r^2 \le \frac{3}{4}, \\[4pt] \frac{1}{8} + \frac{1}{4}\log\frac{1}{4(1 - r^2)}, & \frac{3}{4} \le r^2 < 1. \end{cases}$$
   - In the 1-cut phase ($u \le \frac{3}{4}$), the unique equilibrium measure is the Chebyshev deformation $\sigma_\lambda(x) = \frac{1 + (4u - 2) T_2(x)}{\pi\sqrt{1 - x^2}}$ on $[-1, 1]$ (nonnegative iff $u \le \frac{3}{4}$).
   - In the 2-cut phase ($u \ge \frac{3}{4}$), the support splits into $[-1, -a] \cup [a, 1]$ with exact inner edge $a = \sqrt{4 r^2 - 3}$; under the pushforward $u = x^2$ ($\Sigma(\mu) = \frac{1}{2}\Sigma(\nu)$), $\nu$ is the exact soft-edge arcsine deformation $\frac{1 + t}{\pi\sqrt{1 - t^2}}$ on $[a^2, 1]$, strictly satisfying `Lemma 2.2` in the gap $(-a, a)$.
   - Across $r_c = \frac{\sqrt{3}}{2}$ ($u_c = \frac{3}{4}$), $\Phi_{\infty, 2}$ is $C^2$-smooth ($f = \frac{1}{8}, f' = 1, f'' = 4$) with an exact **third-order Gross–Witten–Wadia phase-transition jump** $\Delta \frac{\dd^3 \Phi_{\infty, 2}}{\dd(r^2)^3}\big|_{3/4} = 32$.

2. **Exact Closed-Form 1-Cut & 2-Cut Solution of `(1.11)` for $(p, q) = (4, 2)$ and Third-Order Phase Transition:**
   - With $b_4 = 2\cdot 3^{-1/4}$, $b_2 = 2$, $r_{4,2}^4 = \frac{16}{27}$, and critical splitting point $r_c = (4/5)^{1/4}$ ($u := r^4 \in [\frac{16}{27}, 1)$):
     $$\Phi_{4, 2}(r) = \begin{cases} \frac{1}{8}\log\frac{2 + 3\beta}{3} + \frac{(3\beta - 1)(\beta - 1)}{16}, & \frac{16}{27} \le r^4 \le \frac{4}{5}, \\[6pt] \frac{1}{8}\log\frac{1}{3(1 - r^4)}, & \frac{4}{5} \le r^4 < 1, \end{cases}$$
     where $\beta = \frac{3 r^4 - 2 + r^2\sqrt{9 r^4 - 4}}{2} \in [\frac{1}{3}, 1]$ inverts $r^4 = \frac{(1 + \beta)^2}{2 + 3\beta}$.
   - In the 1-cut phase, the unique equilibrium measure on $[-a, a]$ ($a^4 = \frac{16}{2 + 3\beta}$) is $\tilde{\sigma}_\beta(t) = \frac{2}{\pi}\sqrt{1 - t^2}\bigl((1 - \beta) + 4\beta t^2\bigr) = \frac{1 - (1-\beta)T_2(t) - \beta T_4(t)}{\pi\sqrt{1 - t^2}}$; in the 2-cut phase ($5 r^4 \ge 4$), the pushforward $\nu = (x \mapsto x^2)_\# \mu$ is the shifted Wigner semicircle on $[r^2 - 2\sqrt{1 - r^4}, r^2 + 2\sqrt{1 - r^4}] \subset [0, \infty)$.
   - Across $u_c = \frac{4}{5}$, $\Phi_{4, 2}$ is $C^2$-smooth ($f = \frac{1}{8}\log\frac{5}{3}$, $f' = \frac{5}{8}$, $f'' = \frac{25}{8}$) with an exact **third-order phase-transition jump** $\Delta\frac{\dd^3 \Phi_{4, 2}}{\dd(r^4)^3}\big|_{4/5} = \frac{125}{4} - \frac{375}{512} = \frac{15625}{512} = \frac{5^6}{2^9}$.

3. **Exact Global Intersection Duality, Universal Derivative Law, and $(p \leftrightarrow q)$ Curvature Reciprocity (`Theorem 1.1`, all $0 < p \neq q < \infty$):**
   - Under $r \mapsto 1/r$ on $[s_{p,q}, r_{p,q}]$, the implicit parameter satisfies $a_{q,p}(1/r) \equiv a_{p,q}(r)/r$, leaving the quadratic deviation in `(1.7)` invariant and yielding the **exact global duality identity**
     $$\mathcal{I}_{p,q}(r) - \mathcal{I}_{q,p}(1/r) \equiv \frac{1}{2}\log\frac{b_p}{r b_q} + \frac{1}{4}\Bigl(\frac{1}{q} - \frac{1}{p}\Bigr) \qquad \forall\, r \in [s_{p,q}, r_{p,q}].$$
   - Setting $x = (b_p/a_{p,q}(r))^p$, the factor $((p + q)x - q)$ cancels identically between $\frac{\dd \mathcal{I}_{p,q}}{\dd x}$ and $\frac{\dd x}{\dd(\log r)}$, yielding the **universal one-line derivative law**
     $$\frac{\dd \mathcal{I}_{p,q}}{\dd(\log r)} = \frac{p + q}{2(p - q)}(x - 1)\Bigl(x + \frac{p - q}{p + q}\Bigr) \qquad \forall\, r \in (s_{p,q}, r_{p,q}].$$
   - Consequently, $\mathcal{I}_{p,q}$ is $C^1$ across $r = s_{p,q}$ (slope $-\frac{1}{2}$), strictly convex in $\log r$ on $(s_{p,q}, r_{p,q}]$, exhibits an exact **second-order phase-transition jump** $\Delta\frac{\dd^2 \mathcal{I}_{p,q}}{\dd(\log r)^2}\big|_{s_{p,q}} = \frac{2 p q^2}{(p - q)^2}$ (converging to $2p$ as $q \to \infty$), and satisfies exact $(p \leftrightarrow q)$ reciprocity with the critical curvature $\frac{\dd^2 \mathcal{I}_{p,q}}{\dd(\log r)^2}\big|_{r_{p,q}^-} = \frac{2 p^2 q}{(p - q)^2}$.

4. **Universal Left–Right Gaussian Curvature Matching & Explicit Quadratic Closure of `(1.8)` for $p = 2q$:**
   - At $r = r_{p,q}$, the subcritical intersection rate obeys $\mathcal{I}_{p,q}(r_{p,q}(1 - \delta)) = \frac{p^2 q}{(p - q)^2}\delta^2 + O(\delta^3)$, matching our exact supercritical difference rates $\Phi_{4,2}$ ($C_{4,2} = 8$) and $\Phi_{\infty, 2}$ ($C_{\infty, 2} = 2$) identically from both sides.
   - For every $p = 2q$ (and dually $q = 2p$), `(1.8)` reduces to $3 b_{2q}^{2q} X^2 - 3(b_q r)^q X + 1 = 0$ ($X = a^{-q}$), whose smaller positive root $a_{2q,q}(r)$ is given explicitly by the `+` branch $a_{2q,q}(r)^{-q} = \frac{3(b_q r)^q + \sqrt{9(b_q r)^{2q} - 12 b_{2q}^{2q}}}{6 b_{2q}^{2q}}$ across $[s_{2q,q}, r_{2q,q}]$.

---

## Verification Summary

- **Zero-float pure-$\mathbb{Q}$ verifier:** [`verify_schatten_ball_sharp.py`](verify_schatten_ball_sharp.py) — `AST_AUDIT: float_lits=0 float_calls=0 banned_imports=0`, runtime `0.17s`, `SHA256-16: 522652ef247f91a7`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`SchattenBallSharp.lean`](SchattenBallSharp.lean) — compiles under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, and **`0 Classical.choice`** across all 7 headline theorems (`phi_inf2_third_order_transition`, `phi_42_one_cut_chebyshev_and_moments`, `phi_42_two_cut_threshold_and_third_order_jump`, `intersection_global_duality_cancellation`, `intersection_universal_derivative_cancellation`, `intersection_jump_curvature_reciprocity_and_match`, `implicit_a_quadratic_closure_2q`).
