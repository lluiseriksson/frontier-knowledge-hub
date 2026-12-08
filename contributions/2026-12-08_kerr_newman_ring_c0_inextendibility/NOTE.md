# arXiv:2612.08523 — Global $C^0$-Inextendibility of Charged Kerr-Newman Deformations

- **arXiv:** `2612.08523`
- **Contribution ID:** `2026-12-08_kerr-newman-ring-c0-inextendibility-08523`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only Lean 4.36.0 theorems covering:
1. Charged Kerr-Newman-(A)dS Carter metric invariants $\Sigma = r^2 + a^2\cos^2\theta$, $A(r) = (r^2+a^2)(1-\lambda r^2) - 2Mr + q^2$, $B(\theta) = 1+\lambda a^2\cos^2\theta$, and ring-limit values $A(0) = a^2 + q^2 > 0$, $\Xi_{\mathbb C} = 1 + \lambda a^2 > 0$.
2. Exact mixed-class stationary timelikeness collar bound (`eq:mixed-class`): $C\sigma^2 \le q^2/4 \implies k(T,T) \le -\frac{q^2}{2\Sigma} + C\Sigma \le -\frac{q^2}{4\Sigma}$ for all $0 < \Sigma \le \sigma$, plus supercritical critical ratio $C_* = \frac{a^2+q^2}{a^2(1+a^2)}$.
3. Exact helical Killing ring-limit identity (`eq:helical-class`): $\Sigma g(Z,Z)|_{r=0,\theta=\pi/2} = -(a^2+q^2)(1-a\Omega)^2 + a^2(1-a\Omega)^2 = -q^2(1-a\Omega)^2 < 0$ for every admissible $\Omega$ with $1 - a\Omega \ne 0$.
4. Axial norm barrier $N^2 = -g(X,X) \to \frac{a^2 q^2}{\Sigma \Xi_{\mathbb C}^2} \to \infty$ (`eq:intro-axial-ring-limit`) and stationary limit $-\Sigma g(T,T) \to q^2$.
