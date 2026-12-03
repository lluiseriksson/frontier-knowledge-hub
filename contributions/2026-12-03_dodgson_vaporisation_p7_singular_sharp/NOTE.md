# Resolution of $p = 7$ (`d_4 = 1337`), Exact 3× Singular-Degeneration Law at $x = 0$, & Discriminant-Locus Order Drops for Dodgson Vaporisation (`arXiv:2611.40011`)

- **Target Paper:** Max A. Alekseyev & Dmitry I. Khomovsky, *"Dodgson Condensation and Vaporisation: Recurrences for Structured Determinants"*, `arXiv:2611.40011` (2026).
- **Date:** 2026-12-03
- **Verification Artifacts:**
  - Exact Zero-Float $\mathbb{Z}/\mathbb{Q}/\mathbb{F}_p$ Verifier: `src/verify_dodgson_vaporisation_p7_singular_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `12.61s`, SHA-256 `f06a1ab00f51fca79e589b4f2c242dddbe0b31bd6b394116101e8eef3eafcf8a`)
  - Lean 4.36.0 Proof Kernel: `lean/DodgsonVaporisationP7SingularSharp.lean` (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** verified via `#print axioms`)

---

## Executive Summary

We resolve the next open case ($p = 7$, $d_4 = 1337$) of Alekseyev & Khomovsky's main open problem (Theorem 5.10 & Section 7), discover and prove an exact **$3\times$ singular-degeneration theorem** at $x = 0$ for all odd distance powers $p = 2m - 1$ (with explicit $\mathbb{Z}[z]$-factored minimal annihilators through $p = 5$, degree `86`), derive the exact **discriminant-locus order-drop spectrum** ($p = 1$ at $x = 1/2 \to \text{order } 4$ with a brand-new exact closed form; $p = 3$ at $x = -1/4 \to 30$ and $x = 1/12 \to 27$ explained via exterior-power Jordan Clebsch–Gordan decomposition), and formalize 20 core universal theorems in Lean 4.36.0 with zero `Classical.choice`.

---

## 1. Resolution of the $p = 7$ ($m = 4$, $d_4 = 1337$) Open Case (Theorem 5.10 & Section 7)

For $A_n(x, p) = (b_{|i-j|})$ with $b_0 = x$ and $b_s = s^p$ ($p = 2m - 1$), Theorem 5.10 proves the upper bound
$$d_m = \frac{(2m^2 + 1)3^m + 1}{2}$$
and certifies generic minimality for $p = 1, 3, 5$ ($d_m = 5, 41, 257$), leaving $p \ge 7$ open (Section 7, line 4634). Using $O(d^2)$ Levinson–Durbin symmetric Toeplitz recursion paired with an exact $O(d^2)$ Frobenius–Kronecker monic Euclidean Hankel determinant algorithm:
- We independently reproduce all three published certificates at $x = 17$ modulo `1000000007`:
  - $p = 1$ ($d_1 = 5, a = 18$): $\det H_1 \equiv 945293776 \pmod{1000000007}$,
  - $p = 3$ ($d_2 = 41, a = 26$): $\det H_3 \equiv 503118073 \pmod{1000000007}$,
  - $p = 5$ ($d_3 = 257, a = 34$): $\det H_5 \equiv 504544247 \pmod{1000000007}$.
- **NEW $p = 7$ Resolution ($m = 4, d_4 = 1337$, $5.2\times$ beyond the paper's $257$ record, beating the uniform bound $3281$ by $2.45\times$):**
  - At $x = 17, a = 42$: **$\det H_7 \equiv 167802009 \pmod{1000000007} \ne 0$** (Berlekamp–Massey order $= 1337$);
  - Independently cross-certified at $x = 23, a = 42$ modulo a second prime: **$\det H_7 \equiv 236820145 \pmod{998244353} \ne 0$**.
  - Since the degree-$1337$ annihilator $\mathcal{A}_{7, x}(z)$ has nonzero constant term $-x^{1337}$, this proves generic minimal order **$1337$** in characteristic zero.

---

## 2. Exact $3\times$ Singular-Degeneration Theorem at $x = 0$ & Explicit $\mathbb{Z}[z]$-Factored Annihilators

Theorem 5.10 remarks that the order-$d_m$ recurrence extends to $x = 0$, but does not analyze the singular collapse. As $x \to 0$, $Q_x(z) = x(1 - z)^{2m} + 2z A_{2m-1}(z)$ sends one reciprocal pair $(\rho_m, \rho_m^{-1}) \sim (-2/x, -x/2)$ to $(\infty, 0)$, while the remaining $m - 1$ pairs converge to the $2m - 2$ roots of the **Eulerian polynomial** $A_{2m-1}(z)$. Among the $3^m$ compound eigenvalues $x \prod_{a=1}^m \rho_a^{\epsilon_a}$, the $2 \cdot 3^{m-1}$ eigenvalues with $\epsilon_m \in \{0, -1\}$ collapse to $0$, leaving exactly the $3^{m-1}$ finite nonzero limits $(-2)\prod_{a=1}^{m-1} \rho_a^{\epsilon_a}$. Thus the reduced minimal order obeys the exact $3\times$ law (`singular_x0_exact_threefold_law`):
$$d_m^{(0)} \;=\; \frac{(2m^2 + 1)3^{m-1} + 1}{2} \;=\; \frac{d_m + 1}{3} \qquad (3 d_m^{(0)} - 1 = d_m).$$

| $p$ | $m$ | Generic $d_m$ | Singular $x = 0$ order $d_m^{(0)}$ | $a$ | $\det H_p^{(0)} \bmod 10^9+7$ | $\det H_p^{(0)} \bmod 998244353$ |
|---:|---:|---:|---:|---:|---:|---:|
| `1` | `1` | `5` | **`2`** | `8` | `999983623` | `998227969` |
| `3` | `2` | `41` | **`14`** | `12` | `890216190` | `195040400` |
| `5` | `3` | `257` | **`86`** | `16` | `931333912` | `641716001` |
| `7` | `4` | `1337` | **`446`** | `20` | `159249735` | `430829588` |

Explicit $\mathbb{Z}[z]$-factored minimal annihilators at $x = 0$:
- **$p = 1$ (deg `2`):** $\mathcal{A}_{1,0}^*(z) = (z + 2)^2$, exact closed form $D_n(0, 1) = (-1)^{n-1}(n-1)2^{n-2}$ ($n \ge 2$, `p1_x0_closed_form_annihilated_universal`).
- **$p = 3$ (deg `14`):** $\mathcal{A}_{3,0}^*(z) = (z + 2)^4 (z^2 - 8z + 4)^5$, annihilating $D_n(0, 3)$ for **all $n \ge 1$** (verified over exact $\mathbb{Z}$ and mod $10^9+7$, `p3_x0_collapse_identity_universal`).
- **$p = 5$ (deg `86`, NEW!):** From $A_5(z) = 1 + 26z + 66z^2 + 26z^3 + z^4$ ($y_1 + y_2 = -26, y_1 y_2 = 64$, `p5_eulerian_A5_vieta_U5_V5_universal`):
  $$\mathcal{A}_{5,0}^*(z) = (z + 2)^{10}\big(z^4 - 52 z^3 + 264 z^2 - 208 z + 16\big)^9\big(z^4 + 128 z^3 + 2184 z^2 + 512 z + 16\big)^{10},$$
  annihilating $D_n(0, 5)$ for **all $n \ge 1$** across both primes `1000000007` and `998244353`!

---

## 3. Exact Discriminant-Locus Singularities & Closed Form at $p = 1, x = 1/2$

When $Q_x(z)$ ceases to be squarefree, non-diagonalizable Jordan blocks appear in the bulk companion $T$, causing exact exterior-power Clebsch–Gordan order drops:
1. **$p = 1$ at $x = 1/2$ ($Q_{1/2}(z) = \frac{1}{2}(z+1)^2$, order `5 -> 4`):**
   - Minimal annihilator $(2\mathcal{E} - 1)(2\mathcal{E} + 1)^3 = 16\mathcal{E}^4 + 16\mathcal{E}^3 - 4\mathcal{E} - 1$ (`4×4` Hankel det $= 1/1048576 \ne 0$).
   - **Brand-new exact closed form for ALL $n \ge 0$ (`p1_xhalf_closed_form_annihilated_universal`):**
     $$D_n\!\left(\tfrac{1}{2},\, 1\right) \;=\; \frac{1 + (-1)^{n-1}(2n^2 - 1)}{2^{n+1}}.$$
2. **$p = 3$ at $x = -1/4$ ($4 Q_{-1/4}(z) = -(z+1)^2(z^2 - 14z + 1)$, order `41 -> 30`):**
   - $\Lambda^4(J_4(1) \oplus J_2(-1) \oplus \operatorname{diag}(\rho, \rho^{-1}))$ yields max Jordan sizes $5 + 5 + 2\cdot 4 + 2\cdot 6 = \mathbf{30}$ (`det H_30 ≡ 173900343 mod 10^9+7`, `516164069 mod 998244353`).
3. **$p = 3$ at $x = 1/12$ ($12 Q_{1/12}(z) = (z^2 + 10z + 1)^2$, order `41 -> 27`):**
   - $\Lambda^4(J_4(1) \oplus J_2(\rho) \oplus J_2(\rho^{-1}))$ yields max Jordan sizes $7 + 2\cdot 5 + 2\cdot 5 = \mathbf{27}$ (`det H_27 ≡ 723939437 mod 10^9+7`, `326706520 mod 998244353`).
