# arXiv:2612.06426 — Off-Shell Color-Kinematics Duality for Self-Dual Yang-Mills Theory

- **arXiv:** `2612.06426`
- **Contribution ID:** `2026-12-08_sdym_offshell_bv_box_algebra`

## Formalized Results
Exact zero-float rational verification over differential forms $\Omega^\bullet(\mathbb Q[x_0, x_1, x_2, x_3])$ and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Reiterer $\mathrm{BV}_\square$ / obstructed dg-BV identities on Riemannian differential forms (`eqs:leib d dagger`, `s2 derived`, `d ddagger`, `d s2`, `d dagger s2`):
   - $d^2 = 0$, $(d^\dagger)^2 = 0$, $[d, d^\dagger] = \square$, $[d^\dagger, \wedge] = s_2$, $[d^\dagger, s_2] = 0$, $[d, s_2] = [\square, \wedge]$.
2. Exact Schouten-Nijenhuis failure bracket algebra (`eq:schouten`, `eq:s2 Poisson`, `eq:Jacobi s2`):
   - Graded symmetry $s_2(\omega, \eta) = (-1)^{|\omega||\eta|} s_2(\eta, \omega)$
   - Poisson Leibniz compatibility $s_2(\omega_1, \omega_2 \wedge \omega_3) = s_2(\omega_1, \omega_2) \wedge \omega_3 + (-1)^{(|\omega_1|-1)|\omega_2|} \omega_2 \wedge s_2(\omega_1, \omega_3)$
   - Graded Jacobi identity $s_2(s_2(\omega_1,\omega_2),\omega_3) + (-1)^{|\omega_2||\omega_3|} s_2(s_2(\omega_1,\omega_3),\omega_2) + (-1)^{|\omega_1|(|\omega_2|+|\omega_3|)} s_2(s_2(\omega_2,\omega_3),\omega_1) = 0$.
3. Explicit machine verification of ALL axioms across polynomial 0-, 1-, 2-, and 3-forms in 4D Euclidean space.
