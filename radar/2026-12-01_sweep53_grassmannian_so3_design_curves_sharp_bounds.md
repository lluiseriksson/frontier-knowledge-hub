# Frontier Radar — Sweep #53: Explicit $t^3$/$t^2$ Agmon Lower Bounds, Antipodal-Quotient Halving, and Pure-Geodesic Designs on $\operatorname{Gr}_{2,4}$ & $\operatorname{SO}(3)$

- **Date:** 2026-12-01
- **Sweep:** #53 | **Contribution:** #61 | **Opportunity:** `OPP-2026-12-01-69`
- **Source:** M. Ehler, C. Karner, & P. R. López-Gómez, *Asymptotically optimal $t$-design curves on $\operatorname{Gr}_{2,4}$ and $\operatorname{SO}(3)$*, `arXiv:2611.34992v1` (Nov 2026).
- **Package:** `contributions/2026-12-01_grassmannian-so3-design-curves-sharp-bounds-and-halving/`

---

## Key Breakthroughs Shipped

1. **Universal Ring-Level Frobenius Isometry ($\operatorname{Gr}_{2,4}$):**
   Exact algebraic proof over $\mathbb{Z}$ that $\mathcal{P} : (\mathbb{S}^2 \times \mathbb{S}^2)/\{\pm 1\} \to \operatorname{Gr}_{2,4}$ satisfies $\mathcal{P}(-u,-v) = \mathcal{P}(u,v)$ and $\|\mathrm{d}\mathcal{P}(u,v;\dot{u},\dot{v})\|_F^2 = \|\dot{u}\|^2 + \|\dot{v}\|^2$ identically (ratio $1$).
2. **First Explicit Closed-Form Rational $t^3$ Lower Bound on $\operatorname{Gr}_{2,4}$ (Perfect-Square Energy Miracle):**
   Proved for ALL $k \in \mathbb{N}$:
   $$\dim \operatorname{Pol}_k(\operatorname{Gr}_{2,4}) = \binom{(k+1)^2+1}{2}, \quad S_0(k) = \frac{k(k+2)(k^2+2k+3)}{2}, \quad 4 S_1(k) = (k+1)^2 S_0(k).$$
   Hence every $2k$-design curve satisfies $\ell_{\operatorname{Gr}_{2,4}}(\Gamma_{2k}) \ge \frac{2 S_0(k)}{k+1} = (k+1)^3 + (k+1) - \frac{2}{k+1} > \frac{1}{8}(2k)^3$ ($k=1$: $9$; $k=2$: $\frac{88}{3}$, boosted by resolvent weights $\tau = 2/15$ to $> 30.7$, $+4.77\%$).
3. **Exact $\operatorname{SO}(3)$ Agmon Closed Forms & King–Mixon Lift:**
   Proved $S_0^{\operatorname{SO}(3)}(k) = \frac{k(4k^2+12k+11)}{3}$ and $S_1^{\operatorname{SO}(3)}(k) = \frac{k(k+1)(k+2)(2k+1)(2k+3)}{15}$ for all $k \in \mathbb{N}$, yielding $\ell_{\operatorname{SO}(3)}(\Gamma_{2k}) > 2k^2$ and $\ell_{\operatorname{SO}(3)}(\Gamma_2)^2 \ge \frac{243}{2}$ ($\ell \ge 11.023$, beating the asymptotic King–Mixon lift $\approx 8.450$ by $>30\%$).
4. **Universal $2\times$–$4\times$ Antipodal-Quotient Halving Across $\operatorname{Gr}_{2,4}$, $\operatorname{SO}(3)$, and $\operatorname{Gr}_{1,d}$:**
   Even-parity sector dichotomy + sign-matched $\le \pi/2$ connectivity eliminates the antipodal-doubling penalty in Theorem `thm:optimal-curves-G24` (cutting Section 4's $2$-design from 8 to 6 copies, $78.29 \to 58.72$), and half-curve projection halves Theorem `thm:optimal-curves-SO3` ($2\ell \to \ell$) and Proposition `thm:optimal-curves-G1` ($\sqrt{2}\ell \to \frac{\sqrt{2}}{2}\ell$).
5. **Exact Pure-Geodesic Designs on $\operatorname{Gr}_{2,4}$:**
   Single great-circle $1$-design ($2\pi$); connected 18-great-circle 4-regular Eulerian $3$-design $\Gamma_3^{\mathrm{oct}}$ ($36\pi$, halving $72\pi$, integrating all 136 functions of $\operatorname{Pol}_3$); 36 pure-$\{0,\pm 1\}$ $(1,1)$-geodesics (3 Eulerian 6-vertex components, 0 residual on 108 $\operatorname{Pol}_2$ monomials); and exact $\mathbb{Q}(\sqrt{6})$ $S_4$ 24-geodesic system ($12x^2 + 12x - 5 = 0$, $B^2 - 4x^2 > 0$).

---

## Verification Evidence

- **Python (`verify_design_curves_gr24_so3.py`):** `python -W error`, `AST_AUDIT: 0/0/0 PASS`, `SHA256-16: d6ca60939c16f956`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 (`DesignCurvesGr24SO3.lean`):** `lean -DwarningAsError=true`, `EXIT=0` (`6.74s`), 7/7 headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`gr24_s4_qsqrt6_exact_cert` literally 0-axiom).
- **Follow-up Opportunity (`OPP-2026-12-01-69`):** Close the remaining factor-of-$\sim 1.9$ constant gap at $t=2$ on $\operatorname{Gr}_{2,4}$ ($> 30.7$ lower bound vs $58.72$ upper bound) via non-uniform spectral LP / Christoffel-Darboux optimal kernels and connected non-axis-aligned $(1,1)$-geodesic Eulerian tours.
