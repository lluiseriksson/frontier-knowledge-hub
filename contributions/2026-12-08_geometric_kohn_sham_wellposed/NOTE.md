# arXiv:2612.07267 — Well-Posedness of the Geometric Time-Dependent Kohn–Sham Equations on the Torus

- **Authors:** Asbjørn Bækgaard Lauritsen, Mathieu Lewin, Jakob Oldenburg
- **arXiv:** `2612.07267`
- **Contribution ID:** `2026-12-08_geometric_kohn_sham_wellposed`

## Formalized Results
Exact zero-float rational/complex-rational verification over $\mathbb Q[i]$ and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Degenerate orthogonal projection principal symbol $P(\boldphi) = I_N - \frac{\boldphi\boldphi^*}{|\boldphi|^2}$ (`eq:geometric_KS_vague`, `rmk.Schrodinger.simple`): Hermitian symmetry, idempotence $P^2 = P$, $\operatorname{rank}(P) = N - 1$, kernel $\ker P = \operatorname{span}(\boldphi)$, and exact pointwise density conservation $\partial_t |\boldphi|^2 = 0$ & kinetic energy conservation for $\cG = 0$.
2. Topological unitary frame straightening (`Sec. 1.1`): constructing unitary $U \in U(N)$ mapping $\boldphi = |\boldphi| U e_1$ so $U^* P(\boldphi) U = I_N - e_1 e_1^*$ freezes the degenerate Laplacian symbol to constant coefficients across space-time.
3. Exact TDDFT density constraint differential identities (`eq:W_KS_noM`, `eq:geometric_KS_noM.expanded`): $2\Re(\boldphi^*\Delta\boldphi) = \Delta|\boldphi|^2 - 2|\nabla\boldphi|^2$ on polynomial trigonometric modes and exact Lagrange-multiplier recovery $W = \frac{\partial_t \rho}{2\rho} + \frac{\Im(\boldphi^*\Delta\boldphi)}{\rho}$ preserving $|\boldphi|^2 = \rho$ along the flow.
4. Analytic Nash–Moser two-norm Duhamel contraction algebra (`thm.abstract`, `def.solution.abstract`, `def.norms.sigma`): $H^2(\mathbb T^D)$ Banach-algebra condition $D \in \{1,2,3\}$ and strip shrinking law $T' = T \sigma' / \sigma$.
