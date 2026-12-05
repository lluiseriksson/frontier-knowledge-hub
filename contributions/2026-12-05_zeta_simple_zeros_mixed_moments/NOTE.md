# Simple Zeros of the Riemann Zeta-Function via Local Multiplicity & Mixed Moments (`arXiv:2611.34546`)

- **Paper:** Yuanda Xu (Princeton), *Simple zeros of the Riemann zeta-function: a local multiplicity test and long mixed moments* (`arXiv:2611.34546`).
- **Source inspected:** `Xu_simple_zeros.tex` (`1-220`)
- **Core Mathematical Breakthroughs:**
  1. **Record Simple & Distinct Zero Lower Bounds under RH (`thm:main`, `thm:distinct`):**
     Raises the conditional lower bound on simple zeros of $\zeta(s)$ from $19/27 \approx 70.37037\%$ (Conrey–Ghosh–Gonek / Bui–Heath-Brown 2013) to **$71.27406684\%$**, and distinct zeros from $84.77\%$ to **$85.36823046\%$**, with explicit rational dual certificates (`0.7073645768` second-order, `0.7094399755` fourth-moment, `0.7127406684` long multi-prime mixed moments; $0.93508798998$ / $0.96754399499$ for primitive Dirichlet $L$-functions under GRH).
  2. **Pointwise Explicit-Formula Witness Coupled to Mollified Derivative (`eq:intro-local`, `eq:intro-cert`):**
     At every zero $\rho$ of multiplicity $m_\rho \ge 2$, a nonnegative kernel $K \ge 0$ with $K(0)=1$, $\widehat K = k$ supported in $[-\psi,\psi]$, $\psi \le 1$ forces $m_\rho \le k(0) - 2\operatorname{Re} J(\rho) + O(1/L)$, hence $\operatorname{Re} J(\rho) \le -a + o(1)$ ($a = 1 - k(0)/2$). Pairing $q = J + a$ with the vanishing Bui–Heath-Brown detector $F(\rho) = \zeta'(\rho)M(\rho)/L$ yields $1 - N_s(T)/N(T) \le \mathbb{E}|1 - F - t q|^2 + o(1)$.
  3. **Bypassing the $T^{1/2}$ Barrier in Mixed Moments (`sec:intro-mixed`):**
     In $\sum_\rho \zeta'(\rho) M(\rho) J(1 - \rho)$, Gonek's lemma produces exponential sums $e(pm/h)$ where the *long* prime variable $p \le T^\psi$ sits in the numerator and only the *short* mollifier variable $h \le T^\theta$ ($\theta < 1/2$) is the modulus.
  4. **Exact Fejér Rational Sketch (`sec:sketch`, exact Q verification):**
     For $k(u) = (1 - |u|)_+$, $a = 1/2$, Bui–Heath-Brown taper $f(u) = 1 - u - 2u^2$:
     - $A = \frac{19}{24}$, $V = \frac{19}{72}$, $\mu = -\frac{1}{6}$, $V_J = \frac{1}{18}$, $\mathbb{E}(J+a) = \frac{1}{3}$,
     - $C = \int_0^1 (1 - u)\,\mathfrak c(u)\,du = \frac{203}{1920}$, $\mathrm{gap} = \frac{1}{3} - \frac{AC}{V} = \frac{31}{1920}$, $D_J = V_J - \frac{C^2}{V} = \frac{115519}{8755200}$,
     - Optimal $t = \frac{141360}{392159}$ raises $\frac{19}{27}$ to $\frac{276640}{392159} > \frac{19}{27}$, while a hard second-order ceiling of $0.7073646063$ motivates fourth moments of short polynomials and bounded-prime-factor products ($d \le 8$, length $T^{2\theta}$).
- **Artifacts:**
  - Exact rational verifier: `verify_zeta_simple_zeros_mixed_moments.py`
  - Zero-axiom Lean 4 formalization: `ZetaSimpleZerosMixedMoments.lean`
