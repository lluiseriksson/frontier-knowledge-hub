# Quasilinear Hyperbolic Wave Speeds & Exact PINN Boundary Consistency (arXiv:2612.08037)

- **Source:** arXiv:2612.08037 (*Numerical Approximation of Quasilinear Hyperbolic Problems: A Comparison of PINNs and HHT-alpha Finite Element Methods*)
- **Python verifier:** [verify_quasilinear_hyperbolic_pinn_wave_speed.py](verify_quasilinear_hyperbolic_pinn_wave_speed.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [QuasilinearHyperbolicPinnWaveSpeed.lean](lean/QuasilinearHyperbolicPinnWaveSpeed.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact Dirichlet boundary satisfaction (`lem:pinn-bc`) via smooth distance-to-boundary lifting factors $(x-a)(b-x)$ vanishing identically at both spatial endpoints.
2. Constitutive strict monotonicity (`lem:monotonicity-wave-speed`): $\sigma(\varepsilon) = \varepsilon / \sqrt{1 - \beta^2 \varepsilon^2}$ yields tangent wave speed $c_\theta = \rho^{-1/2}(1 - \beta^2\varepsilon_\theta^2)^{-3/4} > 0$ on $(-1/\beta, 1/\beta)$.
3. Exact collocation consistency and admissibility safety margin $\beta^2|\varepsilon_\theta|^2 \le 1 - \delta_{\mathrm{adm}}$ when total weighted PINN loss vanishes.
