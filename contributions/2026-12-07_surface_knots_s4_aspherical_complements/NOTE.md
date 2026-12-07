# arXiv:2612.07915 (`math.GT`) — Surface Knots in $S^4$ with Aspherical Complements

- **Title:** Surface knots in $S^4$ with aspherical complements
- **Author:** R. İnanç Baykur
- **arXiv ID:** `2612.07915`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Aspherical Surface Exteriors Across Every Positive Genus (`thm:main`):** Constructing equivariant torus surgeries on four product blocks $P_i \times Q_j$ inside $\Sigma_2 \times \Sigma_2$ with free orientation-preserving involution $\tau = \rho \times \sigma$ yields smooth orientable surfaces $F_g \subset S^4$ for every $g \ge 1$ whose exteriors $E(F_g)$ are aspherical and whose genus-$1$ boundary tori carry incompressible $\mathbb{Z}^3 \hookrightarrow \pi_1(E_m)$.
2. **Infinitely Many Pairwise Nondiffeomorphic Torus Exteriors (`prop:SW`):** By tracking dual-core surgeries with quadratic Seiberg–Witten invariants $\mathrm{SW}_{X_{n+1}}(k_n) = a + bn + cn^2$ ($c = \pm 1$) and maximal basic-class values $q_m := \max_k |\mathrm{SW}_{X_m}(k)|$, $q_m$ grows strictly for large $m$, distinguishing infinitely many nondiffeomorphic compact torus exteriors in $S^4$.
3. **Homological Irreducibility (`sec:asphericity`):** Aspherical genus-$g$ exteriors satisfy $\operatorname{rk} H_2(E(F_g); \mathbb{Z}) = 2g > 2h$ for any lower-genus surface $h < g$, precluding any positive-genus unknotted summands.

## Verification Artifacts
- Exact Python verifier: `verify_surface_knots_s4_aspherical_complements.py` (pure stdlib integer verifier checking $4$-block decomposition into $2$ quotient blocks, product Euler $\chi(\Sigma_2 \times \Sigma_2) = 4$, dual-surgery framing matrix determinant $|\det| = 1$, quadratic Seiberg–Witten second-difference invariance $\Delta^2 = 2c = \pm 2$ and strict monotonicity above threshold, and $H_2$-rank irreducibility $2g > 2h$).
- Formal Lean 4.36.0 module: `lean/SurfaceKnotsAsphericalS4.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
