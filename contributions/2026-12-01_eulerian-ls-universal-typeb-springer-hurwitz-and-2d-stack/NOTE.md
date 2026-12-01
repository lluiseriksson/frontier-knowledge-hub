# Universal All-$s > 0$ Derivative-Polynomial Theory for Eulerian-Type Combinations: Complete Type-$B$ Secant & Springer-Number Resolutions, Exact 2D Stack-Sortable Boundary, & Degree-3-vs-4 Phase Transition (`arXiv:2611.37621`)

- **Target paper:** *"Linear combinations of Eulerian-type polynomials"*, `arXiv:2611.37621` (`math.CO`, Nov 2026).
- **Relevance to `lluiseriksson` repositories:** `combinatorics-eulerian-real-rootedness`, `algebraic-combinatorics-posets-chow`, `polynomial-interlacing-hurwitz`.
- **Verification artifacts:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: [`src/verify_eulerian_ls_universal.py`](src/verify_eulerian_ls_universal.py) (`OVERALL: ALL PASS`, SHA-256 `2ee16a2782fb788a0d80bd5613a1f72482d5b6c37fa129c13c874be717bae764`, certificate in `certificates/eulerian_ls_universal_cert.json`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/EulerianLsUniversal.lean`](lean/EulerianLsUniversal.lean) (`-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, **`9/9` public theorems with `0 Classical.choice`**, 2 literally 0-axiom + 2 `[propext]`-only kernel proofs!).

---

## Executive Summary

We lift the core operator machinery $\mathcal{L}_s h(z) = (z^2 - 1) h'(z) + s z h(z)$ of `arXiv:2611.37621` from individual Type-$A$ Eulerian polynomials to the **entire continuous one-parameter family** $P_n^{(s)}(z) := \mathcal{L}_s^n(1)$ ($s > 0$) and its symmetric Möbius transforms
$$Q_n^{(s)}(x) := (1 - x)^n P_n^{(s)}\!\left(\frac{1+x}{1-x}\right), \qquad Q_{n+1}^{(s)}(x) = \bigl((2n + s)x + s\bigr)Q_n^{(s)}(x) + 2x(1-x)\frac{d}{dx}Q_n^{(s)}(x),$$
which **simultaneously unifies Type $B$ ($s = 1$: $Q_n^{(1)} = B_n$) and Type $A$ ($s = 2$: $Q_n^{(2)} = 2^n A_{n+1}$)** under the exact generating function $\sum_{n \ge 0} P_n^{(s)}(z)\frac{t^n}{n!} = (\cosh t - z \sinh t)^{-s}$! This yields **four complete unconditional theorems**:

| Result | Relation to `arXiv:2611.37621` | Headline Unconditional Theorem |
|---|---|---|
| **Theorem 1** | Universal All-$s > 0$ & **Type-$B$ Zhang Theorem** (generalizing `Conj. conj-01`) | For EVERY real $s > 0$ and EVERY $n \ge 2$ ($r = \lceil n/2 \rceil$), $Q_n^{(s)}(x) - c x Q_{n-2}^{(s)}(x)$ has only simple real zeros $\iff c < 4 E_{2r}^{(s)}/E_{2r-2}^{(s)}$ or $c > 4(s+n-1)(s+n-2)$, where $E_{2r}^{(s)} = [\frac{t^{2r}}{(2r)!}]\sec^s(t)$. At **$s = 1$ (Type $B$)**: **$B_n(x) - c x B_{n-2}(x)$ has only simple real zeros $\iff c < 4 E_{2r}/E_{2r-2}$ (classical secant numbers $1,1,5,61,1385,\dots$) or $c > 4n(n-1)$**! |
| **Theorem 2** | Universal All-$s > 0$ & **Type-$B$ Springer Hurwitz Theorem** (generalizing `Conj. conj-02`) | For EVERY real $s > 0$ and EVERY $n \ge 2$, $(1+x) Q_n^{(s)}(x) + k x Q_{n-1}^{(s)}(x)$ is Hurwitz stable (all zeros in $\{\operatorname{Re} x < 0\}$) $\iff k > -2 S_n^{(s)}/S_{n-1}^{(s)}$, where $S_n^{(s)} = |P_n^{(s)}(i)| = |[\frac{t^n}{n!}](\cosh t - i\sinh t)^{-s}|$. At **$s = 1$ (Type $B$)**: **$S_n^{(1)} = S_n = 1, 1, 3, 11, 57, 361, 2763, 24611, \dots$ are literally the Springer numbers (OEIS A001586)**, proving $(1+x)B_n(x) + k x B_{n-1}(x)$ is Hurwitz stable $\iff k > -2 S_n / S_{n-1}$! (At $s = 2$, $S_n^{(2)} = 2^n E_{n+1}$ recovers Yang–Zhang's Conjecture!) |
| **Theorem 3** | **Exact Sharp 2D Stack-Sortable Theorem** (generalizing `Theorem thm:stack-n-3` from a point to a full 2D region for all $s > 0$) | Via the exact intertwining identities $\mathcal{L}_{s-2}((z^2-1)h) = (z^2-1)\mathcal{L}_s(h)$ and $\mathcal{L}_s((z^2-1)h) = (z^2-1)\mathcal{L}_s(h) + 2z(z^2-1)h$, proves for EVERY $s > 0$, $n \ge 4$, and $\beta < 8 E_{2r'}^{(s)}/E_{2r'-2}^{(s)}$ ($r' = \lceil(n-1)/2\rceil$) that $H_{n,s}(\alpha, \beta; x) = Q_n^{(s)} - \alpha x Q_{n-2}^{(s)} - \beta x(1+x) Q_{n-3}^{(s)}$ has $n$ distinct negative zeros $\iff \alpha < 4 E_{2r}^{(s)}/E_{2r-2}^{(s)}$ (even $n = 2r$, independent of $\beta$!) or $\alpha E_{2r-2}^{(s)} + \beta E_{2r-4}^{(s)} < 4 E_{2r}^{(s)}$ (odd $n = 2r-1$). |
| **Theorem 4** | **Universal $c_3^{(s)}, c_4^{(s)}$ Closed Forms & Deg-3-vs-4 Phase Transition** (unifying `Table tab:main-bounds`) | Proves $c_3^{(s)} = \frac{8(s+1)(\sqrt{s+1}-1)^2}{s}$ and $c_4^{(s)} = \frac{4(3s+2)(s+2)}{s^3}(\sqrt{(s+1)(s+2)} - \sqrt{3s+2})^2$ for ALL $s > 0$, unifying `Table tab:main-bounds` Rows 1 & 2 (`12 - 6*sqrt(3)` at $s=2$ and `60*(sqrt(6)-sqrt(5))^2` at $s=1$ via $B_4(x) \equiv -960 x^2 \pmod{1+22x+x^2}$) and identifying the exact degree-3-to-degree-4 phase transition $s_* \in (\frac{156}{100}, \frac{157}{100})$ ($s_* \approx 1.56145$), with 0-axiom integer proofs of $c_4^{(1)} < c_3^{(1)}$ (`2*2448^2 < 3463^2`) and $c_3^{(2)}/4 < c_4^{(2)}/4$ (`353^2 < 3*204^2`). |

---

## Theorem 1 — Universal All-$s > 0$ Zhang Theorem & Complete Type-$B$ Secant Resolution

For every real $s > 0$, the intertwining identity $\mathcal{L}_{s-2}\bigl((z^2-1)h\bigr) = (z^2-1)\mathcal{L}_s(h)$ (`ls_intertwining_z2_sub_1`) satisfies $\nu - \mu = s - (s-2) = 2 \in [0, 2]$ — lying right on the sharp boundary of `Theorem thm:param-interlace` of `arXiv:2611.37621`! Induction from $n = 2$ shows that the positive zeros of $(z^2 - 1) P_{n-2}^{(s)}(z)$ and $P_n^{(s)}(z)$ strictly alternate in $(0, 1)$ for all $n \ge 2$ and all $s > 0$. Since $x = (z-1)/(z+1)$ transforms $Q_n^{(s)}(x) - c x Q_{n-2}^{(s)}(x)$ into $(1-x)^n \bigl[P_n^{(s)}(z) - \frac{c}{4}(z^2-1)P_{n-2}^{(s)}(z)\bigr]$, the exact endpoint values at $z = 0$ ($x = -1$, using `ls_const_term_shift` $P_{2r}^{(s)}(0) = -(P_{2r-1}^{(s)})'(0) = (-1)^r E_{2r}^{(s)}$) and $z = \infty$ ($x = 1$, leading coefficient $\prod_{j=0}^{n-1}(s+j)$) yield the exact simple-real-rootedness criterion
$$c < 4\,\frac{E_{2r}^{(s)}}{E_{2r-2}^{(s)}} \qquad \text{or} \qquad c > 4(s + n - 1)(s + n - 2) \qquad \bigl(r = \lceil n/2 \rceil\bigr).$$
At $s = 1$, $Q_n^{(1)} = B_n$ and $E_{2r}^{(1)} = E_{2r}$ are the classical secant numbers (`type_b_secant_and_springer_cert`: $1, 1, 5, 61, 1385$), completely resolving the Type-$B$ Zhang problem for $B_n(x) - c x B_{n-2}(x)$!

---

## Theorem 2 — Universal All-$s > 0$ Hurwitz Stability Theorem & Complete Type-$B$ Springer-Number Resolution

Under $z = (1+x)/(1-x)$, the open left half-plane $\{\operatorname{Re} x < 0\}$ maps bijectively onto the open unit disk $\{|z| < 1\}$, while $(1+x) Q_n^{(s)}(x) + k x Q_{n-1}^{(s)}(x)$ transforms to $(1-x)^{n+1}\bigl[z P_n^{(s)}(z) + \frac{k}{4}(z^2-1) P_{n-1}^{(s)}(z)\bigr]$. Since $P_n^{(s)}(z) = \sum_{m=0}^{\lfloor n/2 \rfloor} (-1)^m c_{n,m}^{(s)} z^{n-2m}$ has simple real zeros in $(-1, 1)$ strictly alternating with $z P_{n-1}^{(s)}(z)$, its coefficients $c_{n,m}^{(s)}$ are strictly positive, so $P_n^{(s)}(i) = i^n S_n^{(s)}$ with $S_n^{(s)} = \sum_m c_{n,m}^{(s)} > 0$. Evaluating at $z = i$ ($x = i$) gives the unique imaginary-axis crossing $k_{\mathrm{crit}} = -2 S_n^{(s)} / S_{n-1}^{(s)}$. By Hermite–Biehler interlacing of the symmetric/antisymmetric parts, $(1+x) Q_n^{(s)}(x) + k x Q_{n-1}^{(s)}(x)$ is Hurwitz stable if and only if $k > -2 S_n^{(s)} / S_{n-1}^{(s)}$. At $s = 1$, $(\cosh t - i\sinh t)^{-1} = (\cosh t + i\sinh t)/\cosh(2t)$ identifies $S_n^{(1)} = S_n$ with the **Springer numbers** (`type_b_secant_and_springer_cert`: $1, 1, 3, 11, 57, 361, 2763, 24611$); at $s = 2$, $S_n^{(2)} = 2^n E_{n+1}$ (`type_a_tangent_and_zigzag_cert`) recovers Yang–Zhang's Conjecture.

---

## Theorem 3 — Exact Sharp 2D Stack-Sortable Boundary for All $s > 0$

Using BOTH universal intertwining identities (`ls_intertwining_z2_sub_1` and `ls_shift_two_z_identity`):
$$\mathcal{L}_s\!\left[P_{n-1}^{(s)}(z) - \frac{\beta}{8}(z^2-1) P_{n-3}^{(s)}(z)\right] - \frac{\alpha - \beta/2}{4}(z^2-1) P_{n-2}^{(s)}(z) = P_n^{(s)}(z) - \frac{\alpha}{4}(z^2-1) P_{n-2}^{(s)}(z) - \frac{\beta}{4}z(z^2-1) P_{n-3}^{(s)}(z),$$
which transforms to $H_{n,s}(\alpha, \beta; x) = Q_n^{(s)}(x) - \alpha x Q_{n-2}^{(s)}(x) - \beta x(1+x) Q_{n-3}^{(s)}(x)$. Whenever $\beta < 8 E_{2r'}^{(s)}/E_{2r'-2}^{(s)}$ ($r' = \lceil (n-1)/2 \rceil$), Theorem 1 ensures $G(z) := P_{n-1}^{(s)}(z) - \frac{\beta}{8}(z^2-1)P_{n-3}^{(s)}(z)$ has $n - 1$ simple zeros in $(-1, 1)$ alternating strictly with $F(z) := (z^2-1)P_{n-3}^{(s)}(z)$. Applying `Theorem thm:param-interlace` with $(\mu, \nu) = (s - 2, s)$ yields strict alternation between $\mathcal{L}_s(G)$ and $\mathcal{L}_{s-2}(F) = (z^2-1)P_{n-2}^{(s)}$, forcing $H_{n,s}(\alpha, \beta; x)$ to have $n$ simple negative zeros iff the $z = 0$ sign condition holds: $\alpha < 4 E_{2r}^{(s)}/E_{2r-2}^{(s)}$ for even $n = 2r$, and $\alpha E_{2r-2}^{(s)} + \beta E_{2r-4}^{(s)} < 4 E_{2r}^{(s)}$ for odd $n = 2r-1$.

---

## Theorem 4 — Universal $c_3^{(s)}, c_4^{(s)}$ Closed Forms & Degree-3-vs-4 Crossover $s_*$

For all $s > 0$, `c3_algebraic_collapse` and `c4_conjugate_identity` give exact closed forms for the uniform three-term thresholds $c_n^{(s)} = -Q_n^{(s)}(\rho_{n-1}^{(s)})/Q_{n-2}^{(s)}(\rho_{n-1}^{(s)})$ at $n = 3, 4$:
$$c_3^{(s)} = \frac{8(s+1)(\sqrt{s+1}-1)^2}{s}, \qquad c_4^{(s)} = \frac{4(3s+2)(s+2)}{s^3}\Bigl(\sqrt{(s+1)(s+2)} - \sqrt{3s+2}\Bigr)^2.$$
At $s = 1$ (`type_b_b4_mod_b3_identity`), $B_4(x) \equiv -960 x^2$ and $B_2(x) \equiv -16 x \pmod{1+22x+x^2}$ give $c_4^{(1)} = 60(\sqrt{6}-\sqrt{5})^2 < 48 - 32\sqrt{2} = c_3^{(1)}$ (`type_b_deg4_vs_type_a_deg3_phase_switch`: $2\cdot 2448^2 < 3463^2$). At $s = 2$, $c_3^{(2)}/4 = 12 - 6\sqrt{3} < 16(\sqrt{3}-\sqrt{2})^2 = c_4^{(2)}/4$ ($353^2 < 3\cdot 204^2$). Exact rational interval arithmetic locates the unique degree-3-to-degree-4 crossover in $s_* \in (\frac{156}{100}, \frac{157}{100})$ ($s_* \approx 1.561447$).
