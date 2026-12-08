# Convex Structure & Variational Equivalence of the Multi-Species Crisanti–Sommers and Hopf Formulas (Cycle #1483)

- **Source paper:** `arXiv:2612.07384` (*The convex structure of the Crisanti--Sommers formula for multi-species spin glasses*, Hong-Bin Chen, Victor Issa, Jean-Christophe Mourrat)
- **Verification suite:** [verify_crisanti_sommers_hopf.py](verify_crisanti_sommers_hopf.py) (exact `fractions.Fraction`, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [CrisantiSommersHopf.lean](lean/CrisantiSommersHopf.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

For mean-field $D$-species spherical spin glasses (`Sph`) and centered soft-spin/Ising models with non-strictly convex covariance $\xi(x) = \sum_{k \ge 1} \sum_{s_1,\dots,s_k} \Delta^2_{s_1,\dots,s_k}\prod x_{s_j}$:

1. **Crisanti–Sommers $\equiv$ Hopf Equivalence (`t.CS=Hopf`) via Inverse-Square Legendrian Change of Variables:**
   On the change of variables $\mathsf{p} = \lambda_\infty \odot (\Phi \circ Q_\zeta)$ for a $\lambda_\infty$-admissible pair $(\zeta, \Phi) \in \mathcal{A}_{\lambda_\infty}$ ($\sum_{d=1}^D \lambda_{\infty,d}\Phi_d(a) = a$):
   - Discrete-level Abel/Stieltjes summation proves the exact covariance cancellation
     $$\xi(\lambda_\infty) - \int_0^1 (\xi_{\lambda_\infty} \circ \Phi)'(a)\zeta([0,a])\,\d a = \int_0^1 \xi(\mathsf{p}(r))\,\d r,$$
     showing $\mathrm{(C\text{--}S)} = \mathrm{(Hopf)}$ holds even when $\xi$ is **non-convex** (bypassing the Parisi formula).
   - For finite-step monotone overlap measures $\rho = \mathcal{L}_{\mathsf{p}}$, setting $\Delta(x) = \int_x^1 \rho([0,u])\,\d u$ and $G'(x) = \frac{1}{2}\Delta(x)^{-2}$ gives the exact algebraic telescoping identity $b - 2\int_{G(x)}^T \eta([0,y])\,\d y = \Delta(x)^{-1}$ at $b = (1 - x_*)^{-1}$ and shifts the horizon cleanly via $b_{\nu, T+\Delta} = b_{\nu,T} + 2\Delta$ (Lemma `l.finite-horizon`).

2. **Fenchel–Legendre Structure & Hopf–Lax = Hopf (`t.Hopf-Lax=Hopf`):**
   For convex $\xi$, $(t\xi)^\ast(t\nabla\xi(x)) = t(x\cdot\nabla\xi(x) - \xi(x)) = t\theta(x)$ (identifying Parisi optimizers $\mathsf{q}' = t\nabla\xi(\mathsf{p})$), while external field $h \in \mathbb{R}^D$ enters solely by quadratic path translation $\mathrm{Hopf}_h(t,\mathsf{q}) = \mathrm{Hopf}_0(t, \mathsf{q} + \frac{h^{\odot 2}}{2}) - \frac{1}{2}\lambda_\infty \cdot h^{\odot 2}$, reducing uniqueness (`c.unique_max_CS`) to strict concavity of $\psi_{\mathrm{sph},0}$ via $\zeta = \mathcal{L}_{\bar{a}}$ and $\lambda_\infty \odot \Phi(\bar{a}(r)) = \bar{\mathsf{p}}(r)$.
