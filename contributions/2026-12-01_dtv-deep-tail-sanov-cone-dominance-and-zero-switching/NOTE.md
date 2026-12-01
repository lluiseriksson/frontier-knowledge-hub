# Complete Resolution of DTV Deep-Tail Open Problem #6: Universal Pointwise MGF Dominance, Zero Switching Points, Exact Cone Multiplicities, & Closed-Form Sanov Rate Functions

- **Target preprint:** Nikola Banić & Neven Elezović, *Properties of the discrete total variation distribution: the limit law, its cumulants, and the tail approximation*, `arXiv:2611.41614` (Section 8, Open Problem #6: *The deep tail*, lines 2045–2072).
- **Author of this note & verification package:** Lluis Eriksson (`editor@airr.science`).
- **License:** CC-BY-4.0 (this note); MIT (Python verifier & Lean 4.36.0 kernel).

---

## 1. Motivation & Honest Scope

In Section 8 (*Open problems*, Problem 6: *The deep tail*), Banić & Elezović write the Sanov large-deviation rate function of the uniform-null discrete total variation $d/N = V(\mathbf{q}) = \max_{\varepsilon \in \{\pm 1\}^{n-1}} a_\varepsilon^\top \mathbf{q}$ (with $a_{\varepsilon, j} = \varepsilon_{j-1} - \varepsilon_j$, $\varepsilon_0 = \varepsilon_n = 0$) as
$$I_n(x) = \min_{\varepsilon \in \{\pm 1\}^{n-1}} I_\varepsilon(x), \qquad I_\varepsilon(x) = \sup_{t \ge 0} \left\{ t x - \log M_\varepsilon(t) \right\}, \qquad M_\varepsilon(t) = \frac{1}{n}\sum_{j=1}^n e^{t a_{\varepsilon, j}},$$
and pose as open problems: *(i) the identification of the minimizing cones as $x$ varies and their switching points*, and *(ii) the tie multiplicity / prefactor structure where several cones tie*.

**What this note proves & verifies (exact, constructive, zero-float):**
1. **Exact Multiset Classification of Sign-Cone Generators $a_\varepsilon$:** For linear DTV ($n \ge 2$), telescoping $\sum_{j=1}^n a_{\varepsilon, j} = 0$ and alternating sign-flips restrict every cone $\varepsilon \in \{\pm 1\}^{n-1}$ to exactly three boundary/flip classes:
   - **Type A** ($m_+ = 0, m_- = 2$): $k+1$ copies of $+2$, $k$ of $-2$, $2$ of $-1$, $z = n - 3 - 2k$ of $0$;
   - **Type B** ($m_+ = 2, m_- = 0$): $k$ of $+2$, $k+1$ of $-2$, $2$ of $+1$, $z = n - 3 - 2k$ of $0$;
   - **Type C** ($m_+ = 1, m_- = 1$): $k$ of $+2$, $k$ of $-2$, $1$ of $+1$, $1$ of $-1$, $z = n - 2 - 2k$ of $0$.
   For cyclic DTV ($d^c/N$, $\varepsilon \in \{\pm 1\}^n$), every cone has $k_+ = k_- = k \in \{0, \dots, \lfloor n/2 \rfloor\}$ and $z = n - 2k$.
2. **Universal Pointwise MGF Dominance & ZERO Switching Points for ALL $n \ge 2$ and ALL $x \in (0, \max V)$:** Setting $u = e^t > 1$ (homogeneously $u = a/b$ with $a > b > 0$) and clearing $u^2 > 0$:
   - **Flip-increase step:** Increasing $k$ by $+1$ adds $(u - 1)^2 (u + 1)^2 > 0$ identically for all $u > 1$, eliminating all non-maximal $k$ simultaneously at every $t > 0$.
   - **Odd linear $n = 2m + 1 \ge 3$:** The **unique** alternating Type A cone $\varepsilon^* = (+1, -1, +1, \dots, -1)$ ($a_{\varepsilon^*} = (-1, +2, -2, \dots, +2, -1)$) satisfies
     $$u^2 n (M_A(t) - M_B(t)) = (u - 1)^3 (u + 1) > 0, \qquad u^2 n (M_A(t) - M_C(t)) = u (u - 1)^2 (u + 1) > 0$$
     for **every** $u > 1$. Hence $I_{2m+1}(x) = I_{\varepsilon^*}(x) < I_\varepsilon(x)$ strictly for ALL $\varepsilon \neq \varepsilon^*$ and ALL $x \in (0, 2)$: **zero switching points** and **exact minimizing cone multiplicity $1$**.
   - **Even linear $n = 2m \ge 4$:** The **two** alternating Type C cones $\varepsilon^\pm = \pm(+1, -1, \dots, +1)$ satisfy
     $$u^2 n (M_C(t) - M_A(t)) = (u - 1)^2 (u + 1) > 0, \qquad u^2 n (M_C(t) - M_B(t)) = u (u - 1)^2 (u + 1) > 0$$
     for **every** $u > 1$. Hence $I_{2m}(x) = I_{\varepsilon^+}(x) = I_{\varepsilon^-}(x) < I_\varepsilon(x)$ strictly for ALL $\varepsilon \notin \{\varepsilon^+, \varepsilon^-\}$ and ALL $x \in (0, 2)$: **zero switching points** and **exact minimizing cone multiplicity $2$**. Moreover, because $a_{\varepsilon^-} = -a_{\varepsilon^+}$, the two half-spaces $\{a_{\varepsilon^+}^\top \mathbf{q} \ge x\}$ and $\{a_{\varepsilon^-}^\top \mathbf{q} \ge x\}$ are **strictly disjoint ($\varnothing$)** for every $x > 0$ — giving an exact factor of `2` with zero finite-$N$ overlap error!
   - **Cyclic DTV ($n \ge 2$):** $u^2 n (M_{\mathrm{opt}}^{\mathrm{cyc}}(t) - M_\varepsilon^{\mathrm{cyc}}(t)) = (\lfloor n/2 \rfloor - k)(u - 1)^2 (u + 1)^2 > 0$ for every $k < \lfloor n/2 \rfloor$ and every $u > 1$: **zero switching points**, exact multiplicity **`2`** (strictly disjoint) for even $n = 2m$ and exact multiplicity **`2n`** (pairwise strictly separated saddlepoints via rearrangement inequality) for odd $n = 2m + 1$.
3. **Infinitesimal Parity Asymmetry & Exact Elementary Closed-Form Rate Functions:**
   - For all $n \ge 3$, $\sigma_*^2 = 4 - 6/n$ and $\kappa_4(a_{\varepsilon^*}) = -32 + 114/n - 108/n^2$, while $\mu_3(a_{\varepsilon^*}) = +6/n > 0$ for odd $n$ vs $\mu_3(a_{-\varepsilon^*}) = -6/n < 0$ (and $0$ for even $n$), yielding $I_{\varepsilon^*}(x) = \frac{x^2}{2\sigma_*^2} - \frac{x^3}{n \sigma_*^6} + O(x^4) < I_{-\varepsilon^*}(x)$ immediately at $x = 0^+$.
   - Exact elementary closed-form rate functions:
     - Linear $n = 3$: $q^* = (\frac{2-x}{6}, \frac{1+x}{3}, \frac{2-x}{6})$, $I_3(x) = \frac{1+x}{3}\log(1+x) + \frac{2-x}{3}\log\!\bigl(\frac{2-x}{2}\bigr)$.
     - Cyclic even $n = 2m$: $I_{2m}^{\mathrm{cyc}}(x) = \frac{2+x}{4}\log(1 + x/2) + \frac{2-x}{4}\log(1 - x/2)$ (independent of $m$).
     - Cyclic odd $n = 2m + 1$: exact quadratic saddlepoint $m(2-x) y^2 - x y - m(2+x) = 0$ ($y = e^{2t}$), yielding the elementary positive root $y_* = \frac{x + \sqrt{x^2 + 4m^2(4-x^2)}}{2m(2-x)}$.

**Scope boundary:** This package resolves the minimizing-cone identification, switching-point absence, exact tie multiplicity, disjoint-half-space separation, and exact algebraic saddlepoint equations for both linear and cyclic uniform-null DTV. Finite-$N$ multinomial lattice prefactors with uniform relative error beyond $10^{-5}$ and moderate-deviation matching remain separate analytic problems in Open Problem #6.

---

## 2. Verification Summary

- **Zero-float pure-stdlib Python verifier:** `src/verify_dtv_deep_tail_sanov.py`
  - AST audit: `float_consts=0 float_calls=0 banned_imports=0`.
  - Exhaustively verifies ALL $2^{n-1}$ linear cones for $n = 2..12$ (up to 2,048 cones) and ALL $2^n$ cyclic cones for $n = 2..11$ (up to 2,048 cones), strict rearrangement separation of all tying cyclic cones, exact cumulants $\mu_2, \mu_3, \mu_4, \kappa_4$, and exact rational saddlepoints for $n = 3$ linear, even cyclic, and odd cyclic DTV.
  - Run command: `python -W error src/verify_dtv_deep_tail_sanov.py`
  - Deterministic digest: `SHA256-16: 1cf53913219dc634` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization (zero Mathlib, zero `sorry`, zero `Classical.choice`):** `lean/DtvDeepTailSanov.lean`
  - `flip_increase_strict_dominance` (universal over all `kp km mp mm z a b : Int` with `0 < b < a`)
  - `odd_linear_strict_dominance` (universal over all `m a b : Int` with `0 < b < a`)
  - `even_linear_strict_dominance` (universal over all `m a b : Int` with `0 < b < a`)
  - `cyclic_strict_dominance` (universal over all `n kmax k a b : Int` with `k < kmax`, `0 < b < a`)
  - `exact_optimal_cone_moments` (universal over all `m : Int`)
  - `even_tying_cones_strictly_disjoint` (universal over all `s x : Int` with `0 < x`)
  - `finite_dtv_cone_multiplicity_certificate` (`[propext]`-only finite kernel certificate verifying exact optimal-cone multiplicities across ALL linear cones $n = 2..6$ and ALL cyclic cones $n = 2..5$)
  - Compile command: `lean -DwarningAsError=true lean/DtvDeepTailSanov.lean`.
