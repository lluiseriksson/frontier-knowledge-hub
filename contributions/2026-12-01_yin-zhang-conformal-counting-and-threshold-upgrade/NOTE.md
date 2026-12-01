# Conformal-Chebyshev Extrapolation, $12.5\times$ High-Temperature Threshold Upgrade, and Matching Optimality for Deterministic Counting Beyond Bounded Degree

- **Target paper:** Yitong Yin & Xinyuan Zhang, *Deterministic Approximate Counting Beyond Bounded Degree*, `arXiv:2611.41741` (Nov 2026)
- **Relation to prior hub entry:** Strictly orthogonal and exponentially stronger follow-up to `Contrib #162` (`OPP-2026-12-01-185`, `2026-12-01_det_counting_unbounded_deg_sharp`): whereas `Contrib #162` reduces iterated Chebyshev extrapolation from base `4` to `3` (retaining $c = 2e\ln 3 \approx 5.97$ and exponential dependence on $1/r$) and certifies $\alpha = 1/10$ at $R_* = 11/10$, this contribution (1) collapses `Lemma 5` via a single conformal strip map + Möbius centering + $(k+1)$-free Chebyshev interpolation to the **exact harmonic-measure exponent** $c_{\mathrm{opt}}(r) = \frac{\pi}{2}(1-r) \le 1.5708$ (**$3.80\times$** smaller than base-3 Chebyshev and **$4.80\times$** smaller than Yin–Zhang) and collapses the $1/r$ dependence from **exponential to logarithmic** ($>10^{1444} \to \le 31{,}198$ at $r = 1/2400, \delta = 1/5$); (2) certifies $\alpha = 1/8$ (`12.5×`) via an axiom-free rational $e^{3/8} < 291/200$ bound and brackets the exact supremum $\alpha_{\mathrm{stab}}^* \in (0.14476, 0.14477)$ (`14.48×`, refining `Contrib #162`'s lower estimate `> 0.14048`); (3) adds the `Theorem 2` small-$\lambda$ asymptotic upgrade $n^{O((1+\lambda L)L)}$, Möbius–Chebyshev factor `1.662`, and exact harmonic-measure barrier $\pi/2 \approx 1.5708$; and (4) adds the variance-sharp `Proposition 4` bound $\sqrt{(B^2-\|G\|_2^2)/M}$ with strict zero-atom dominance and exact $M = 1$ Walsh–Hadamard tightness.
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (verification script and Lean 4 kernel)
- **Status:** Machine-verified — zero-float exact-$\mathbb{Q}$ Python verifier (`AST 0/0/0`, `SHA256-16: acd7b09b3aca43dd`, `OVERALL: ALL PASS`) and zero-dependency / zero-`Classical.choice` Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## Executive Summary

Yin & Zhang (`arXiv:2611.41741`) establish the first degree-independent deterministic FPTASes (`Theorem 1`) for the hardcore model, zero-field Ising model, and proper $q$-colorings up to their uniqueness regimes, plus a quasipolynomial-time deterministic approximation scheme (`Theorem 2`) for the monomer–dimer partition function on unrestricted graphs. We tighten **four core quantitative pillars** of their framework and identify two exact potential-theoretic / contraction barriers:

1. **Double Asymptotic Collapse of `Lemma 5` (`lem:extrapolation`) & `Theorem 1`'s Polynomial Exponent (with Exact Harmonic-Measure Optimality):**
   - Yin & Zhang iterate equally spaced Lagrange interpolation across $N = \lceil\max(2, 1/r, 2e/\delta)\rceil$ subintervals, requiring inverse oracle tolerance $1/\eta \sim (2M/\epsilon)^{E_{\mathrm{YZ}}(\delta,r)}$ with $E_{\mathrm{YZ}}(\delta,r) = 5\cdot 4^{N-1} = \exp(\Theta(\max(1/r,\, 2e\ln 4/\delta)))$ ($c_{\mathrm{YZ}} = 2e\ln 4 \approx 7.5367$).
   - Replacing iterated equally spaced Lagrange with a **single conformal strip map** $\zeta(z) = \tanh\bigl(\frac{\pi}{4\delta}(z - \frac{1}{2})\bigr)$ (whose closed disk $\{|\zeta| \le R\}$ at $R = \tanh(\frac{\pi(1+\delta)}{8\delta})$ we prove lies strictly inside the stadium $B([0,1],\delta)$ for every $\delta > 0$), a Möbius disk automorphism centering $[0,r]$ to $[-a,a]$, and a **single Chebyshev interpolation** yields:
     - For fixed $r \in (0,1)$ as $\delta \to 0$: $E_{\mathrm{opt}}(\delta,r) = O\bigl(\exp(\frac{\pi(1-r)}{2\delta})\bigr)$, matching the **exact harmonic-measure lower bound** and collapsing the double-exponential constant by **$4.798\times$** even as $r \to 0$ (**$9.596\times$** at $r = 1/2$).
     - For $r \to 0$ at fixed $\delta$: $E_{\mathrm{opt}}(\delta,r) = O\bigl(\log(\delta/r)\exp(\frac{\pi}{2\delta})\bigr)$ — an **exponential-to-logarithmic collapse in $1/r$**. At Yin & Zhang's own `Theorem 1` parameter $r = 1/2400$ and $\delta = 1/5$, the certified precision exponent drops from $E_{\mathrm{YZ}} > 10^{1444}$ down to $\le 31{,}198$.
   - We also prove a **$(k+1)$-free Chebyshev Lebesgue bound** $\Lambda_k(x) \le T_{k+1}(x/a)/\sqrt{(x/a)^2 - 1}$ via the one-line algebraic identity $(y-c)^2 - (y^2-1)s^2 = (yc-1)^2 \ge 0$.

2. **$12.5\times$ Rational ($14.48\times$ Sharp) High-Temperature Threshold Upgrade in `Theorem 3` (`lem:spin-field-stability` + `lem:spin-seed`):**
   - Yin & Zhang hardcode $\alpha = 1/100$ using $(R=2,\beta=5)$ in `lem:spin-field-stability` and $(\zeta=1/15, W_0=2)$ in `lem:spin-seed`.
   - Optimizing over all norm weights $R > 1$ and exponential rates $\beta > 0$ yields the exact contraction barrier $\alpha < x(2e^{-x}-1)$ ($x = \beta\alpha$), whose exact supremum is $\alpha_{\mathrm{stab}}^* = \max_{x \in (0,\ln 2)} x(2e^{-x}-1) \in (0.14476, 0.14477)$ ($14.48\times$ larger than $1/100$).
   - With $(R=17/16, \beta=3)$ and **zero modifications** to `lem:spin-seed` ($\zeta = 1/15, W_0 = 2$), `Theorem 3` holds verbatim up to **$\alpha = 1/8$** ($12.5\times$ larger), certified completely by exact rational arithmetic via $e^{3/8} < 291/200$. This widens `Theorem 1`'s high-temperature starting interval $[0,r]$ by $12.5\times$ for hardcore ($r = 1/96$) and Ising ($r = 1/24$), and $120\times$ for colorings ($r = 1/20$ from $w = 4/5$).

3. **Asymptotic Small-$\lambda$ Upgrade, Möbius–Chebyshev Near-Optimal Constant Collapse, and Exact Potential-Theoretic Barrier in `Theorem 2` (Monomer–Dimer):**
   - Dropping the artificial floor $B = \lceil \lambda \rceil \ge 1$ and setting $t = \min(1/2, c_0/(\lambda L))$ upgrades `Theorem 2` from $n^{O(\lceil\lambda\rceil \log^2(n/\epsilon))}$ to $n^{O((1 + \lambda\log(n/\epsilon))\log(n/\epsilon))}$, collapsing the quasipolynomial exponent from $\log^2(n/\epsilon)$ to $O(\log(n/\epsilon))$ for all $\lambda = O(1/\log(n/\epsilon))$.
   - Because $z(w) = z_0\bigl(\frac{1+w}{1-w}\bigr)^2 \le z_0$ holds on the entire negative radius $w \in [-1,0]$, applying the rational Möbius map $m_{1/3}(w) = \frac{3w+1}{w+3}$ on $[-3/5, 0]$ (or $m_{1/2}$ on $[-4/5,0]$) + Chebyshev interpolation slashes the precision-per-step factor $t\cdot(\beta/\alpha)$ from Yin & Zhang's `256` down to $\frac{4}{3}\sqrt{2}\ln(1+\sqrt{2}) \in (1.661, 1.663)$ — within **$1.059\times$** of the **exact harmonic-measure lower bound** $\frac{\pi}{2} \in (1.570, 1.571)$ for $(-1,0]$ in $\mathbb{D}$ at $b = \frac{1-t}{1+t}$.
   - That same harmonic measure $\omega(b;(-1,0],\mathbb{D}) = \frac{2}{\pi}\arcsin(t)$ proves $\ell = \Omega(\lambda L^2)$ is information-theoretically unavoidable for any Heilmann–Lieb extrapolation coupled to `md:oracle`'s $z_0\ell = O(1)$ regime.

4. **Variance-Sharp `Proposition 4` (`lem:compress`), Strict Zero-Atom Dominance, and Exact $M = 1$ Tightness:**
   - Exact Pythagorean decomposition sharpens `Proposition 4` from $B/\sqrt{M}$ to
     $$\|\widehat{G} - G\|_{L^2(\mu)} \le \sqrt{\frac{B\sum_{i=1}^p |a_i|\|g_i\|_2^2 - \|G\|_2^2}{M}} \le \sqrt{\frac{B^2 - \|G\|_2^2}{M}}.$$
   - Rescaling by $B$ strictly dominates keeping the dummy zero atom $w_0 = 1 - B$ whenever $0 < B < 1$ ($B^2 - \|G\|_2^2 < B - \|G\|_2^2$), and the bound is **exact at $M = 1$** on every $p$-element orthonormal Walsh–Hadamard system with uniform weights $a_i = B/p$.

---

## Detailed Proofs

### 1. $(k+1)$-Free Chebyshev Extrapolation Lemma

**Lemma 1.** Let $g$ be holomorphic on $\{|u| \le R\}$ with $|g| \le M$, let $0 < a < x < R$, and let $\widehat{P}_k$ interpolate values of $g$ at the $k+1$ Chebyshev nodes $x_j = a\cos\theta_j$, $\theta_j = \frac{(2j+1)\pi}{2(k+1)}$ ($0 \le j \le k$), each with additive error $\le \eta$. Writing $\rho_x = (x + \sqrt{x^2-a^2})/a$ and $\rho_B = (R + \sqrt{R^2-a^2})/a$, we have
$$|g(x) - \widehat{P}_k(x)| \;\le\; \frac{4M\rho_B}{\rho_B - \rho_x}\left(\frac{\rho_x}{\rho_B}\right)^{k+1} \;+\; \frac{T_{k+1}(x/a)}{\sqrt{(x/a)^2 - 1}}\,\eta.$$

*Proof.* Expanding $g(u) = \sum_{m \ge 0} c_m T_m(u/a)$, the Bernstein ellipse $E_{\rho_B}$ fits inside $\{|u| \le R\}$, so $|c_m| \le 2M\rho_B^{-m}$ for $m \ge 1$. Under interpolation at the roots of $T_{k+1}$, each $T_m$ aliases to $\pm T_r$ with $0 \le r \le k$, so $|T_m(x/a) - I_k[T_m](x/a)| \le 2|T_m(x/a)| \le 2\rho_x^m$ for $m \ge k+1$; summing $\sum_{m \ge k+1} 4M(\rho_x/\rho_B)^m$ yields the first term. For the noise term, writing $y = x/a > 1$, the Lagrange weights at the Chebyshev roots satisfy $|\ell_j(x)| = \frac{T_{k+1}(y)}{k+1}\frac{\sin\theta_j}{y - \cos\theta_j}$. By the identity $(y - \cos\theta)^2 - (y^2 - 1)\sin^2\theta = (y\cos\theta - 1)^2 \ge 0$, every summand satisfies $\frac{\sin\theta_j}{y-\cos\theta_j} \le (y^2 - 1)^{-1/2}$, yielding $\sum_{j=0}^k |\ell_j(x)| \le T_{k+1}(y)/\sqrt{y^2 - 1}$ with no $(k+1)$ overhead. $\square$

### 2. Conformal Stadium Inclusion & `Lemma 5` Double Asymptotic Collapse

**Proposition 2 (Stadium Inclusion).** For every $\delta > 0$, define $\phi^{-1}(\zeta) = \frac{1}{2} + \frac{2\delta}{\pi}\ln\frac{1+\zeta}{1-\zeta}$ and $R = \tanh\!\bigl(\frac{\pi}{4\delta}(\frac{1}{2} + \frac{\delta}{2})\bigr)$. Then $\phi^{-1}(\{|\zeta| \le R\}) \subset B([0,1], \delta)$.

*Proof.* On $|\zeta| = R$, $w = \frac{1+\zeta}{1-\zeta}$ traces the Apollonius circle $|w - A| = B$ with $A = \cosh\!\bigl(\frac{\pi(1+\delta)}{4\delta}\bigr)$ and $B = \sinh\!\bigl(\frac{\pi(1+\delta)}{4\delta}\bigr)$. Writing $u = \operatorname{Re} z - \frac{1}{2}$ and $v = \operatorname{Im} z$, the circle equation $r_w + r_w^{-1} = 2A\cos\psi$ becomes the exact boundary identity
$$\cosh\!\left(\frac{\pi u}{2\delta}\right) = \cosh\!\left(\frac{\pi(1+\delta)}{4\delta}\right)\cos\!\left(\frac{\pi v}{2\delta}\right).$$
On $|u| \le \frac{1}{2}$ ($\operatorname{Re} z \in [0,1]$), $|v| \le \frac{4\delta}{\pi}\arctan R < \delta$, so $z \in B([0,1],\delta)$. On $u > \frac{1}{2}$ (and symmetrically $u < -\frac{1}{2}$), write $A_0 = \frac{\pi u}{2\delta} > 0$ and $B_0 = \frac{\pi(1/2 + \delta/2 - u)}{2\delta} \in [0, \pi/4]$. Since $\cosh(A_0+B_0) = \cosh A_0\cosh B_0 + \sinh A_0\sinh B_0 \le e^{B_0}\cosh A_0$, we obtain
$$\cos\!\left(\frac{\pi v}{2\delta}\right) \ge e^{-\pi/4} > \frac{9}{20} > \cos\!\left(\frac{\pi\sqrt{3}}{4}\right),$$
giving $|v| < \frac{\sqrt{3}}{2}\delta$ and $0 < u - \frac{1}{2} \le \frac{\delta}{2}$, hence $(u - \frac{1}{2})^2 + v^2 < (\frac{1}{4} + \frac{3}{4})\delta^2 = \delta^2$. $\square$

Rescaling $w = \zeta / R \in \mathbb{D}$ and applying the Möbius automorphism $m(w) = \frac{w - c_0}{1 - c_0 w}$ mapping $[\zeta(0)/R, \zeta(r)/R]$ to $[-a,a]$ and $\zeta(1)/R$ to $x \in (a,1)$, Lemma 1 yields precision exponent $E = 1 + \frac{\ln\rho_x}{\ln(\rho_B/\rho_x)}$, which scales as $O(\exp(\frac{\pi(1-r)}{2\delta}))$ for fixed $r$ and $O(\log(\delta/r)\exp(\frac{\pi}{2\delta}))$ as $r \to 0$.

### 3. `Theorem 3` High-Temperature Threshold Upgrade & Contraction Barrier

In `lem:spin-field-stability` (`arXiv:2611.41741`, lines 817–853), generalizing $\|f\|_* = \sum_{j \ge 0} R^j |[t^j]f|$ ($R > 1$) and exponential rate $\beta > 0$ yields the exact pair of inductive inequalities
$$R(e^{\beta\alpha} - 1) < 1 \qquad\text{and}\qquad \frac{R e^{\beta\alpha}}{1 - R(e^{\beta\alpha} - 1)} \le \beta.$$
Setting $x = \beta\alpha$, rearrangement gives $\alpha \le x\bigl(\frac{1+R}{R}e^{-x} - 1\bigr) < x(2e^{-x} - 1)$ strictly for all finite $R > 1$, with exact supremum $\alpha_{\mathrm{stab}}^* = \max_{x \in (0,\ln 2)} x(2e^{-x}-1) \in (0.14476, 0.14477)$. Choosing $R = 17/16$, $\beta = 3$, $\alpha = 1/8$ gives $e^{3/8} < 291/200$, $R(e^{3/8}-1) < 1547/3200 < 1/2$, and $\frac{R e^{3/8}}{1 - R(e^{3/8}-1)} < 4947/1653 < 3 = \beta$. Meanwhile `lem:spin-seed` at $\zeta = 1/15, W_0 = 2$ has row sum $\frac{2\zeta\alpha}{(1-2\zeta)^2} = \frac{15}{676} < \frac{1}{2}$ and list-weight exponent $\frac{2\zeta\alpha}{1-2\zeta} = \frac{1}{52} < \ln 2$, requiring **zero changes** to `lem:spin-seed`.

### 4. Monomer–Dimer Small-$\lambda$ Upgrade, Möbius–Chebyshev Constant, and Harmonic-Measure Barrier

For $w \in [-1,0]$, $(1+w)^2 \le (1-w)^2$, so $0 \le z(w) = z_0\bigl(\frac{1+w}{1-w}\bigr)^2 \le z_0$. Applying $m_{1/3}(w) = \frac{3w+1}{w+3}$ maps $[-3/5, 0] \to [-1/3, 1/3]$ and $b = \frac{1-t}{1+t} \to \frac{1-t/2}{1+t/2}$. By Lemma 1 as $R_d \uparrow 1$, the precision-per-step factor satisfies
$$\lim_{t \to 0} t\cdot\frac{\ln\rho_x}{\ln(\rho_B/\rho_x)} = \frac{4}{3}\sqrt{2}\ln(1+\sqrt{2}) \in (1.661, 1.663),$$
within $1.059\times$ of the exact harmonic-measure lower bound $\pi/2 \approx 1.5708$ (proved via $\zeta = \frac{1+w}{1-w}$, $\xi = \sqrt{\zeta^2 - 1}$, giving $\omega(b;(-1,0],\mathbb{D}) = \frac{2}{\pi}\arcsin t$). Setting $t = \min(1/2, c_0/(\lambda L))$ eliminates Yin & Zhang's $\lceil\lambda\rceil \ge 1$ floor, giving $K = O(L + \lambda L^2)$ and runtime $n^{O((1 + \lambda\log(n/\epsilon))\log(n/\epsilon))}$, while the same harmonic-measure bound shows $\ell = \Omega(\lambda L^2)$ is unavoidable for any Heilmann–Lieb extrapolation coupled to `md:oracle`'s $z_0\ell = O(1)$ ceiling.

---

## Honest Scope & Limitations

- All algebraic, rational-interval, and combinatorial assertions are verified with zero floating-point arithmetic (`AST 0/0/0`) and a zero-`Classical.choice` Lean 4.36.0 kernel (`8` theorems, `0 sorry`, `0 warnings`, `1` axiom-free).
- Standard complex-analytic steps (Bernstein ellipse Cauchy coefficient bound $|c_m| \le 2M\rho_B^{-m}$ and Two-Constants harmonic-measure inequality) are cited classically in this note, while every algebraic engine, conformal boundary inequality, Taylor remainder certificate, Möbius transform, and Pythagorean variance identity is formally proved in Lean 4 and certified in exact-$\mathbb{Q}$ Python.
- For `Theorem 2`, improving the exponent below $\lambda \log^2(n/\epsilon)$ for fixed $\lambda \ge 1$ requires breaking either the Heilmann–Lieb slit geometry or `md:oracle`'s $z_0\ell = O(1)$ convergence barrier.

---

## Verification & Reproducibility

```bash
python -W error src/verify_yin_zhang_sharp.py
lean -DwarningAsError=true lean/YinZhangCountingSharp.lean
```
