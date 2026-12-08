# Semi-Fredholm Stability Under Coupling (arXiv:2612.08021)

- **Source:** arXiv:2612.08021 (*Semi-Fredholm stability under coupling: boundary conditions, transport operators and operator matrices*)
- **Python verifier:** [verify_semi_fredholm_radius_coupling.py](verify_semi_fredholm_radius_coupling.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [SemiFredholmRadiusCoupling.lean](lean/SemiFredholmRadiusCoupling.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Finite-rank rigidity (`thmA`) and 1-Lipschitz stability (`prop:lipschitz-radius`) $|r_+(T - B) - r_+(T - C)| \le \|B - C\|$.
2. Exact boundary characteristic reduction (`thmB`, `thmC`, `thmE`) for transport operators $A_\Psi f = f'$, $f(0) = \Psi f(1)$ with $\varphi(a) = 2a / (e^a - 1)$, $2\pi i$-periodic exponential spectral mapping, and algebraic reflection $\varphi(-a) - \varphi(a) = 2a$.
3. Optimal upper-triangular matrix completion (`thmF`): $\sup_{\|C\|\le t} r_+(\mathcal{M}_C) = \min\{\mathfrak{m}_e(A), \sqrt{t^2 + \mathfrak{m}_e(B)^2}\}$ when $\dim R(A)^\perp = \infty$.
