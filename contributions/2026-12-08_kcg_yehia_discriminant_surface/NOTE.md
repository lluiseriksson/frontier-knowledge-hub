# Cycle #1455 — Discriminant Surface of the Integrable Kovalevskaya–Goryachev–Chaplygin–Yehia Case

- **Source:** [arXiv:2612.07849](https://arxiv.org/abs/2612.07849) (`nlin.SI`, `Ryabov_Nikolaenko_arXiv.tex`)
- **Authors:** Pavel E. Ryabov, Stanislav S. Nikolaenko (Financial University / MIPT)
- **Domain:** Integrable Hamiltonian Systems / Algebraic Geometry & Rigid Body Dynamics

## Core Exact Theorems Verified
1. **Spectral Discriminant Factorization (Eq. 1.10):** The discriminant of the quadratic spectral curve $\mathcal{E}(z,\zeta) = 0$ satisfies $\mathcal{D}(z) = 1024 z^2 \mathcal{R}(s)$ with $z^2 = -4s$, isolating the trivial multiplicity-2 branch point $z_0 = 0$.
2. **Elliptic Curve Sum-of-Squares Reduction (Eq. 1.12–1.14):** Setting $u = c_1^2 - c_2^2 - 4c_3 s$, $v = 2(c_1 c_2 - 2c_4 s)$, $P = u^2 + v^2$, $Q = (s+\delta)^2 + 2(s-\delta)\lambda^2 + \lambda^4$, and $w = a^2(c_1^2+c_2^2)(s+\delta-\lambda^2) - 2sB$, one has the exact polynomial identity
   $$-4s\,\mathcal{R}(s) = w^2 - a^4 P Q.$$
3. **Linear-System Jacobian Non-Degeneracy (Theorem 1):** Since $w$ and $w_s$ are affine-linear in $(f, h)$, their Jacobian is identically $\det \frac{\partial(w, w_s)}{\partial(f, h)} = 8s^2 \neq 0$ for all $s \neq 0$, giving the unique explicit rational parametrization $(f(s,w), h(s,w))$ of the discriminant surface $\widetilde{\Sigma}$.
4. **Exceptional Singular Loci $\mathcal{D}_1, \mathcal{D}_2$ (Eq. 1.16–1.17):** $P(s) = u(s)^2 + v(s)^2$ drops degree/gains multiple roots iff $(c_1^2 - c_2^2) c_4 = 2 c_1 c_2 c_3$ ($\mathcal{D}_1$), while the discriminant of quadratic $Q(s)$ equals $\Delta_Q = 16\delta\lambda^2$, vanishing precisely on $\mathcal{D}_2: \delta\lambda = 0$.
