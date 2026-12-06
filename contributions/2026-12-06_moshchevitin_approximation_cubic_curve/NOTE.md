# Rational Approximation on Cubic and Polynomial Curves (`arXiv:2611.35899`, Cycle #1069)

- **Paper:** *Approximation to a real number and its cube by rational numbers*, Nikolay Moshchevitin (`arXiv:2611.35899`).
- **Core Results:**
  1. **Cubic Curve Singular Vectors (Thm. 1 & 2):** Construct transcendental $\xi \in \mathbb{R}$ with $1, \xi, \xi^3$ linearly independent over $\mathbb{Q}$ and uniform dual Diophantine exponent $\hat{\omega}^*((\xi,\xi^3)) \ge \omega_3 = \frac{4+\sqrt{7}}{3} = 2.2152^+$ (and $\hat{\omega} \ge \frac{\sqrt{7}-1}{3}$ by Jarník's identity).
  2. **General Polynomial Curves (Thm. 3):** For every rational polynomial $f$ of degree $d \ge 3$, construct uncountably many transcendental $\xi$ with $\hat{\omega}^*((\xi, f(\xi))) \ge \omega_d$, where $\omega_d = \frac{\tau_d + 1}{d}$ is the largest root of
     $$R_d(\omega) = d^2 \omega^3 - 2d(d+1)\omega^2 + (2d+1)\omega + (d-1), \qquad Q_d(d\omega - 1) = d \cdot R_d(\omega),$$
     satisfying $2 + \frac{3}{4d} < \omega_d < 2 + \frac{3}{4d} + \frac{1}{2d^2}$ ($d \ge 4$).
  3. **CRT Linking Vector $W_\nu \in \mathbb{Z}^3$:** Simultaneous congruences modulo $p_\nu$ and $q_\nu^2$ make $W_\nu = x A_\nu + y B_\nu + z A_{\nu+1}$ integral to bridge consecutive convergent subspaces $\pi_\nu, \pi_{\nu+1}$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_moshchevitin_approximation_cubic_curve.py`) + 20-theorem constructive Lean 4.36.0 proof (`MoshchevitinApproximationCubicCurve.lean`, `0 Classical.choice`, `0 sorry`).
