# Vertex operators for Schur and Schur's Q-functions via exactly solvable lattice models (arXiv:2612.07760)

- **Authors:** Ben Brubaker, Andrew Hardt, Christian Korff (`math.CO`, `math-ph`, `math.RT`)
- **Pure-stdlib zero-float verifier:** [verify_brubaker_hardt_korff_schur_vertex_ops.py](verify_brubaker_hardt_korff_schur_vertex_ops.py) — `54/54` exact-Q checks pass (`CERT_SHA256=0c0016d8fbc350020fc5fa9c63ee7db2432eff85802edd534eaff04c87583d81`).
  - Verifies Heisenberg/twisted-Heisenberg series identities $Q(z) Q(-z) = 1$ and $\exp(2 \sum_{\text{odd}} t^k/k) = (1+t)/(1-t)$ (`lem:heisB`), Bernstein VOA CAR mode anticommutation (`VOA`), Pieri rules, and Jacobi-Trudi/Giambelli determinants (`thm:Aringiso`).
- **Lean 4.36.0 kernel:** [BrubakerHardtKorffSchurVertexOps.lean](lean/BrubakerHardtKorffSchurVertexOps.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
