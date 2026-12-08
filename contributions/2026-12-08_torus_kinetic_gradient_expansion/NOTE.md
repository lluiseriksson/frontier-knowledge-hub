# arXiv:2612.07447 — Gradient Expansion of the Kinetic Energy Functional on the Torus

- **Author:** Mihály A. Csirik
- **arXiv:** `2612.07447`
- **Contribution ID:** `2026-12-08_torus_kinetic_gradient_expansion`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact free Fermi gas Legendre transform (`eq:legendre-TF`): $p(w) = \frac{w^{5/2}}{15\pi^2}$, $\rho = p'(w) = \frac{w^{3/2}}{6\pi^2}$, verifying exact coefficient identity $\frac{1}{6} - \frac{1}{15} = \frac{1}{10} = \frac{3}{5}\cdot 6^{-1}$ for $u\rho - p(u) = c_{\mathrm{TF}}\rho^{5/3}$.
2. Exact rational Taylor series & power-series inversion of the Lindhard response function $D(z) = \frac{1}{2} + \frac{1-z^2}{4z}\log\left|\frac{1+z}{1-z}\right|$ (`rem:sobolev-response`, `fig:lindhard`), proving exact polynomial match $D(z)^{-1} \equiv G(z) = 1 + \frac{1}{3}z^2 + \frac{8}{45}z^4 \pmod{z^6}$ AND certifying the exact sixth-order remainder coefficient $D(z)^{-1} - G(z) = \frac{104}{945} z^6 + O(z^8)$.
3. Exact Hodges fourth-order gradient expansion coefficients (`eq:functionals`): $\frac{1}{9}$ von Weizsäcker factor, fourth-order tensor $[1, -\frac{9}{8}, \frac{1}{3}]$ scaled by $\frac{1}{450\,c_{\mathrm{TF}}}$, and quadratic response consistency $\frac{8}{45} = 2\cdot \frac{1}{450}\cdot \frac{10}{3} \cdot 24$ under Fermi normalization.
4. Sharp Sobolev threshold (`thm:main`, `prop:sobolev-lower`): $0 < \theta < \frac{1}{2}$, $s \ge 12/\theta$, quadratic optimality bound $s \ge 3 - \theta$ from $(h|k|)^{6-2\theta} h^{2\theta} = h^6 |k|^{6-2\theta}$, and slowly varying scaling $h^5 T(h^{-3}\rho)$.
