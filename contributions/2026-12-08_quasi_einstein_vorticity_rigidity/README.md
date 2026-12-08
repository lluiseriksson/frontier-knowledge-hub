# Vorticity Observations and Quantitative Rigidity for Quasi-Einstein Structures (`arXiv:2612.11314`)

- **Cycle:** `#1857` | **Contrib:** `#18368` | **Domain:** `math.AP` (Analysis of PDEs & Differential Geometry)
- **Paper:** *Vorticity observations and quantitative rigidity for quasi-Einstein structures with a negative*, `arXiv:2612.11314`
- **Python Verifier:** [`verify_quasi_einstein_vorticity_rigidity.py`](./verify_quasi_einstein_vorticity_rigidity.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/QuasiEinsteinVorticityRigidity.lean`](./lean/QuasiEinsteinVorticityRigidity.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **First-Order Vorticity & Scalar Bianchi Identities (`Lem. bianchi`):** For smooth quasi-Einstein pairs $(g, X)$ with residual $\eta$, metric dimension $m$, potential $F$, and vorticity $2$-form $\Omega$,
   $$\delta\Omega + \left(1 + \frac{2}{m}\right)\iota_X \Omega = -m\,dF + 2 F X^\flat + \eta, \qquad P_m F = \frac{m+2}{m^2}\delta(\iota_X \Omega) - \frac{1}{m}\delta\eta.$$
2. **Weighted Stationary Density Conservation (`Lem. density`, `Lem. adjoint`):** Normalized stationary weight $\int_M \rho\,dV_g = 1$ satisfying $\operatorname{Div}(\nabla\rho + \rho Y) = 0$ with $0 < c \le \rho \le C$ and centered adjoint operator $-\Delta\chi - s X(\chi) = \psi$ ($\int_M \chi\,d\tau = 0$).
3. **Zero-Residual Divergence Conservation Law ($\eta = 0$):** Exact discrete weighted Bianchi conservation and elliptic-drift multiplier cancellations verified across rational $m \ge 1$ and $3,4$-manifold parameters ($n \in \{3, 4\}$, $Q > n$).
