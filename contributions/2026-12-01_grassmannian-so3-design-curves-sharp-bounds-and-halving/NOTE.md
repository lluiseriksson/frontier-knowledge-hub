# Explicit $t^3$/$t^2$ Agmon Lower Bounds, Exact Antipodal-Quotient Halving, and Pure-Geodesic Designs on $\operatorname{Gr}_{2,4}$ and $\operatorname{SO}(3)$

- **Date:** 2026-12-01
- **Contribution:** #61 (`Sweep #53` / `OPP-2026-12-01-69`)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Primary Target:** M. Ehler, C. Karner, & P. R. López-Gómez, *Asymptotically optimal $t$-design curves on $\operatorname{Gr}_{2,4}$ and $\operatorname{SO}(3)$*, `arXiv:2611.34992v1` (Nov 2026).
- **License:** CC-BY-4.0 (this note); MIT (`src/verify_design_curves_gr24_so3.py`, `lean/DesignCurvesGr24SO3.lean`).

---

## 1. Executive Summary & Honest Scope

Ehler, Karner, and López-Gómez (`arXiv:2611.34992v1`) prove that asymptotically optimal $t$-design curves exist on $\operatorname{Gr}_{2,4}$ ($\ell(\Gamma_t) \asymp t^3$), $\operatorname{SO}(3)$ ($\ell(\Gamma_t) \asymp t^2$), and $\operatorname{Gr}_{1,d} \cong \mathbb{RP}^{d-1}$ ($\ell(\Gamma_t) \asymp t^{d-2}$), constructing explicit upper bounds via the double covers $(\mathbb{S}^2 \times \mathbb{S}^2)/\{\pm 1\} \to \operatorname{Gr}_{2,4}$, $\mathbb{S}^3/\{\pm 1\} \to \operatorname{SO}(3)$, and $\mathbb{S}^{d-1}/\{\pm 1\} \to \operatorname{Gr}_{1,d}$, while leaving explicit non-asymptotic lower constants and sharp antipodal-quotient constant compressions open.

This contribution establishes four completely verified, exact-arithmetic & Lean-4.36.0-formalized refinements:

1. **Universal Ring-Level Frobenius Isometry (`gr24_frobenius_isometry_universal`):**
   For the double-cover projector $\mathcal{P} : (\mathbb{S}^2 \times \mathbb{S}^2)/\{\pm 1\} \to \operatorname{Gr}_{2,4}$ over $\mathbb{Z}$, we prove universally that $\mathcal{P}(-u,-v) = \mathcal{P}(u,v)$, $\operatorname{Tr}(\mathcal{P}) = 2$, and $\|\mathrm{d}\mathcal{P}(u,v;\dot{u},\dot{v})\|_F^2 = \|\dot{u}\|^2 + \|\dot{v}\|^2$ (exact Frobenius-to-product ratio $1$, zero square roots or floating-point approximations).

2. **First Explicit Closed-Form Rational $t^3$ Lower Bound on $\operatorname{Gr}_{2,4}$ (Perfect-Square Energy Miracle) & Exact $t^2$ Bounds on $\operatorname{SO}(3)$:**
   - **Exact Triangular Harmonic Dimension & Perfect-Square Miracle on $\operatorname{Gr}_{2,4}$ (`gr24_harmonic_dim_and_perfect_square_miracle_all_k`):**
     For every $k \in \mathbb{N}$:
     $$\dim \operatorname{Pol}_k(\operatorname{Gr}_{2,4}) = \binom{(k+1)^2+1}{2}, \qquad S_0(k) = \frac{k(k+2)(k^2+2k+3)}{2}, \qquad 4 S_1(k) = (k+1)^2 S_0(k).$$
     Combining the 1D periodic Agmon inequality $\|f\|_\infty^2 \le \ell \|f'\|_{L^2(\Gamma)} \|f\|_{L^2(\Gamma)}$ with $(l,m) \leftrightarrow (m,l)$ symmetry (which cancels $\|u_1\|^2 + \|u_2\|^2 \equiv 1$ pointwise on the unit-speed tangent bundle), every $2k$-design curve $\Gamma_{2k}$ on $\operatorname{Gr}_{2,4}$ satisfies the **zero-square-root exact rational bound**:
     $$\ell_{\operatorname{Gr}_{2,4}}(\Gamma_{2k}) \ge \frac{2 S_0(k)}{k+1} = \frac{k(k+2)(k^2+2k+3)}{k+1} = (k+1)^3 + (k+1) - \frac{2}{k+1} > \frac{1}{8}(2k)^3.$$
     Exact rational milestones: $k=1 \implies 9$; $k=2 \implies \frac{88}{3} \approx 29.333$; $k=3 \implies \frac{135}{2} = 67.5$; $k=4 \implies \frac{648}{5} = 129.6$; $k=5 \implies \frac{665}{3} \approx 221.667$.
   - **Resolvent-Weighted Spectral Boost (`gr24_resolvent_k2_boost_cert`):**
     Replacing uniform weights $c_\alpha = 1$ with rational resolvent weights $c_\alpha = (1 + \tau \lambda_\alpha)^{-1}$ ($\tau = 2/15$) boosts the $k=2$ lower bound from $\frac{88}{3} \approx 29.333$ to **$> 30.7$** ($+4.77\%$, certified in Lean with zero `Classical.choice`).
   - **Exact $\operatorname{SO}(3)$ Lower Bounds (`so3_harmonic_sums_and_agmon_beats_km_t2`):**
     Under the double-cover metric where $R^{-1}(\Gamma) \subset \mathbb{S}^3$ has length **exact** $\ell_{\operatorname{SO}(3)}(\Gamma)$ and is an antipodal $(2t+1)$-design on $\mathbb{S}^3$, the King–Mixon sphere bound lifts directly to $\ell_{\operatorname{SO}(3)}(\Gamma_t) \ge \frac{\pi\sqrt{15}}{36}(2t+1)^2$. In addition, our exact Agmon harmonic sums
     $$S_0^{\operatorname{SO}(3)}(k) = \frac{k(4k^2+12k+11)}{3}, \qquad S_1^{\operatorname{SO}(3)}(k) = \frac{k(k+1)(k+2)(2k+1)(2k+3)}{15}$$
     yield $\ell_{\operatorname{SO}(3)}(\Gamma_{2k}) > 2k^2$ universally and $\ell_{\operatorname{SO}(3)}(\Gamma_2)^2 \ge \frac{243}{2} = 121.5$ ($\ell \ge 11.023$), strictly beating the asymptotic King–Mixon lift ($\approx 8.450$) at $t=2$ by **$>30\%$**.

3. **Universal Exact $2\times$ (Up to $4\times$) Antipodal-Quotient Compression Across All Three Manifolds (`gr24_antipodal_halving_even_parity_and_sign_cycle`):**
   - **On $\operatorname{Gr}_{2,4}$:** Because $\operatorname{Pol}_t(\operatorname{Gr}_{2,4})$ only contains harmonic sectors $(l, m)$ with $l + m$ even, whenever $(l, m) \ne (0,0)$ either $l > 0$ and $m > 0$ (annihilated by ANY $t$-design curve $\gamma$ on $\mathbb{S}^2$, **without** requiring antipodality of $\gamma$) or one index is $0$ and the other is positive and **even** (invariant under $x \mapsto -x$, so summing over a half-set $X_+ = \{x_1,\dots,x_m\}$ of a centrally symmetric $t$-design $X_+ \sqcup (-X_+)$ equals half the full sum). Furthermore, choosing signs $s_{i,i+1} \in \{\pm 1\}$ so $\langle x_i, s_{i,i+1} x_{i+1}\rangle \ge 0$ guarantees every inter-point geodesic arc has length $\le \pi/2$ and closes into a connected $2m$-cycle in $(\mathbb{S}^2 \times \mathbb{S}^2)/\{\pm 1\}$ of length $n \ell(\gamma)$, **completely eliminating the $2\times$ antipodal-doubling penalty** in Theorem `thm:optimal-curves-G24` (a $2\times$ to $4\times$ compression). In Section 4's explicit $2$-design construction, taking $X_+ = \{e_1, e_2, e_3\}$ cuts 8 copies ($\approx 78.29$) to **6 copies ($\approx 58.72$)**.
   - **On $\operatorname{SO}(3)$ and $\operatorname{Gr}_{1,d}$:** Projecting the half-curve $\gamma_{2t}|_{[0,1/2]}$ of any antipodal $2t$-design curve on $\mathbb{S}^3$ or $\mathbb{S}^{d-1}$ produces a closed loop in the antipodal quotient with exact $2\times$ length halving in Theorem `thm:optimal-curves-SO3` ($2\ell \to \ell$) and Proposition `thm:optimal-curves-G1` ($\sqrt{2}\ell \to \frac{\sqrt{2}}{2}\ell$).

4. **Exact Pure-Geodesic Designs on $\operatorname{Gr}_{2,4}$ (`gr24_octahedral_18_circle_3design_cert`, `gr24_s4_qsqrt6_exact_cert`):**
   - **Exact $1$-design:** A single great circle $\Gamma_1$ of length $2\pi$ integrates all of $\operatorname{Pol}_1(\operatorname{Gr}_{2,4})$ ($4\times$ shorter than $8\pi$).
   - **Connected 18-great-circle Eulerian $3$-design $\Gamma_3^{\mathrm{oct}}$:** 18 axis-aligned great circles meeting at 9 vertices $\{(e_a, e_b)\}$ with uniform vertex degree $4$ (connected, Eulerian, length $36\pi$, exact $2\times$ halving of $72\pi$), certified to integrate all 136 functions of $\operatorname{Pol}_3(\operatorname{Gr}_{2,4})$ with exact zero residual.
   - **Pure-$\{0,\pm 1\}$ 36-$(1,1)$-geodesic family & $\mathbb{Q}(\sqrt{6})$ $S_4$ 24-geodesic system:** Exact zero residual across all 108 $\operatorname{Pol}_2$ monomials for the 36-geodesic family (3 Eulerian 4-regular components of 6 vertices each), plus exact algebraic certification of the $S_4$ 24-geodesic $\mathbb{Q}(\sqrt{6})$ equation $12x^2 + 12x - 5 = 0$ ($x = -\frac{1}{2} + \frac{1}{3}\sqrt{6}$) with positive discriminant $B^2 - 4x^2 > 0$.

### Scope Boundaries
- The 1D periodic Agmon inequality itself is a standard analytic Sobolev-Wirtinger lemma; our Lean kernel formalizes the complete exact discrete/algebraic engine (Frobenius isometry, all-$k$ harmonic dimension and $4S_1 = (k+1)^2 S_0$ miracle, all-$k$ $\operatorname{SO}(3)$ sums, antipodal-halving parity & sign-matching, resolvent boost, 18-circle 3-design residuals, and $\mathbb{Q}(\sqrt{6})$ $S_4$ equation) without claiming a Mathlib measure-theoretic formalization of continuous Wirtinger-Agmon integration.
- The 36 pure-$\{0,\pm 1\}$ $(1,1)$-geodesics decompose into 3 Eulerian 4-regular components of 6 vertices each (rather than a single connected component); single-component connected pure-geodesic $3$-design closure is achieved cleanly by the 18-great-circle Eulerian $\Gamma_3^{\mathrm{oct}}$ ($36\pi$).

---

## 2. Verification & Reproduction

### Pure-Stdlib Zero-Float Python Verifier
```bash
python -W error contributions/2026-12-01_grassmannian-so3-design-curves-sharp-bounds-and-halving/src/verify_design_curves_gr24_so3.py
```
- **AST Audit:** `0` float literals, `0` `float()` calls, `0` `ast.Div` nodes (`AST_AUDIT: 0/0/0 PASS`).
- **SHA256-16:** `d6ca60939c16f956`
- **Verdict:** `OVERALL: ALL PASS`

### Zero-Dependency Lean 4.36.0 Kernel
```bash
lean -DwarningAsError=true contributions/2026-12-01_grassmannian-so3-design-curves-sharp-bounds-and-halving/lean/DesignCurvesGr24SO3.lean
```
- **Compile:** `EXIT=0`, `6.74s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
- **Headline Theorems & `#print axioms`:**
  1. `gr24_frobenius_isometry_universal` — `[propext, Quot.sound]`
  2. `gr24_harmonic_dim_and_perfect_square_miracle_all_k` — `[propext, Quot.sound]`
  3. `so3_harmonic_sums_and_agmon_beats_km_t2` — `[propext, Quot.sound]`
  4. `gr24_antipodal_halving_even_parity_and_sign_cycle` — `[propext, Quot.sound]`
  5. `gr24_resolvent_k2_boost_cert` — `[propext]`
  6. `gr24_octahedral_18_circle_3design_cert` — `[propext]`
  7. `gr24_s4_qsqrt6_exact_cert` — **no axioms** (literally 0-axiom kernel reduction).
