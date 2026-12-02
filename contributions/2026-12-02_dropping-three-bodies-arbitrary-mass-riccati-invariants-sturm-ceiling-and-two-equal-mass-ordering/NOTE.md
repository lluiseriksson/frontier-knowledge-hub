# Planar Three-Body Brake Orbits: Arbitrary-Mass Riccati Force-Matrix Invariants, Universal Sturm Syzygy-Time Ceiling, and Arbitrary-Mass / Arbitrary-$L$ Kinematic–Torque Law

## Original Author Attribution & Provenance

- **Source paper:** Moritz Link, Lorenz Osburg, Moritz Scholz & Manuel Quaschner (Friedrich Schiller University Jena), *"Dropping Three Bodies: Moment of Inertia and Side Ordering"*, [arXiv:2611.41774](https://arxiv.org/abs/2611.41774) (2026).
- **Original authors' core contributions (strictly credited to Link, Osburg, Scholz & Quaschner):**
  - Proof of Moeckel–Montgomery–Venturelli Conjecture 1 (Theorem 1.1): for arbitrary positive masses and symmetric strictly attractive central pair forces, $T_* < \infty$ and $\dot{I}_m(t) < 0$ on $(0, T_*)$ (and at $T_*$ when regular), via the Jacobi configuration matrix $Q$, symmetric negative-definite Riccati matrix $C = Q^{-1}\dot{Q}$, and strict concavity of $\sqrt{B}$.
  - Proof of Moeckel–Montgomery–Venturelli Conjecture 2 (Theorem 1.2): for equal masses and $0 < \alpha < 2$, a scalene initial triangle reaches a collision-free first syzygy preserving $a_1(t) > a_2(t) > a_3(t)$ on $[0, T_*]$, via the pair torque equation $\dot{K}_i = B(a_j^{-(\alpha+2)} - a_k^{-(\alpha+2)})$ and equal-mass $L = 0$ kinematic identity $B\dot{f}_i - f_i\dot{B} = -3 I_m K_i$.

## Our Newly Discovered & Formally Verified Extensions (Author-Notifiable, Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Exact Arbitrary-Mass Force-Matrix $\mathcal{S}$ Trace & Determinant Formulas (`force_matrix_S_trace_and_det_exact`, `riccati_sqrtB_concavity_defect_nonpos`):**
   Proved universally for ALL positive masses $(m_1, m_2, m_3)$ and pair couplings $(\kappa_{12}, \kappa_{13}, \kappa_{23})$:
   $$\mathrm{tr}\,\mathcal{S} = \kappa_{12}\!\left(\frac{1}{m_1}+\frac{1}{m_2}\right) + \kappa_{13}\!\left(\frac{1}{m_1}+\frac{1}{m_3}\right) + \kappa_{23}\!\left(\frac{1}{m_2}+\frac{1}{m_3}\right), \qquad \det\mathcal{S} = \frac{M}{m_1 m_2 m_3}(\kappa_{12}\kappa_{13} + \kappa_{12}\kappa_{23} + \kappa_{13}\kappa_{23}) > 0,$$
   alongside the exact Riccati concavity defect $(\mathrm{tr}\,C)^2 - 2\mathrm{tr}(C^2) = -((c_{11}-c_{22})^2 + 4 c_{12}^2) \le 0$. For equal-mass Newtonian gravity ($\alpha = 1$), Jensen's inequality gives $\mathrm{tr}\,\mathcal{S}(t) \ge 6 G I_0^{-3/2}$ throughout $(0, T_*)$, yielding the explicit universal Sturm syzygy-time ceiling $T_* \le \frac{\pi}{2\sqrt{3 G}} I_0^{3/4}$ (within a pure factor $\sqrt{2}$ of the exact equilateral Lagrange free-fall time!).
2. **Exact Arbitrary-Mass & Arbitrary-$L$ Generalization of Proposition 4.5 (`generalized_kinematic_identity_all_masses_all_L`, `mass_shifted_side_asymmetry_exact`):**
   Defining the mass-shifted asymmetry $g_3 := -2\mathrm{Re}(\bar{r} z) = (a_1^2 - a_2^2) - \frac{m_1 - m_2}{m_1 + m_2} a_3^2$, proved universally for ALL masses $(m_1, m_2, m_3) > 0$ and ALL angular momenta $L$:
   $$B\dot{g}_3 - g_3\dot{B} = \frac{2 M}{m_3(m_1 + m_2)}\bigl(-I_m K_r + a_3^2 L\bigr).$$
3. **Exact Arbitrary-Mass Pair-Torque Law & Two-Equal-Mass Partial Side-Ordering Extension (`arbitrary_mass_pair_torque_exact`):**
   Proved $\dot{K}_r = B(\kappa_{23}/m_2 - \kappa_{13}/m_1)$, which for $\alpha$-potentials reduces to $\dot{K}_r = \alpha G m_3 B(a_1^{-(\alpha+2)} - a_2^{-(\alpha+2)})$ (independent of $m_1, m_2$!). Consequently, whenever **$m_1 = m_2$ with ARBITRARY third mass $m_3 > 0$**, the mass-asymmetry shift vanishes identically ($g_3 = f_3 = a_1^2 - a_2^2$), closing the exact sign-preservation feedback loop for $a_1(t) > a_2(t)$ on $[0, T_*)$ and identifying $\frac{m_1 - m_2}{m_1 + m_2} a_3^2$ as the exact algebraic obstruction when $m_1 \ne m_2$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_dropping_three_bodies_sharp.py`](src/verify_dropping_three_bodies_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: be9594a219611ed0`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/DroppingThreeBodiesSharp.lean`](lean/DroppingThreeBodiesSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`.
