# Field Theory of su(n): The Absence of Non-Zero Scatterings (arXiv:2605.26024)

- **Authors:** Eugenia Boffo, Jan Pulmann, Lubos Ravas (`math-ph`, `math.QA`)
- **Pure-stdlib zero-float verifier:** [verify_boffo_pulmann_ravas_sun_scattering.py](verify_boffo_pulmann_ravas_sun_scattering.py) — `220/220` exact checks pass (`CERT_SHA256=636c23a8a0dccbf2303b067663eadb4aceab93b531f6e111890abcd18a15b92b`).
  - Constructs the full Chevalley-Eilenberg dg-algebra $(\Lambda^\bullet \mathfrak{su}(2)^*, \mathrm{d})$ ($d^2=0$ & graded Leibniz on all pairs) and exact Special Deformation Retract $(\pi, e, k)$, verifying Proposition `only-punctual-int` (vanishing of all internal $k$-propagator amplitudes above the 3-point vertex).
  - Verifies the partial homotopy transfer on $\dim I = 1$ ($\tilde{m}_3(e^1, e^2, e^1) = 2 e^2$, shifted $C_\infty$ shuffle symmetries `(1,2)` and `(2,1)`, vanishing quartic trees via $I \times I = 0$) and $\mathfrak{sl}(3)$ exterior power Weyl dimensions matching Table `table-modules` (`SU(3)` Betti numbers `(1,0,0,1,0,1,0,0,1)`).
- **Lean 4.36.0 kernel:** [BoffoPulmannRavasSunScattering.lean](lean/BoffoPulmannRavasSunScattering.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
