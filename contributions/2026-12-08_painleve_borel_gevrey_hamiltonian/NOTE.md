# arXiv:2612.07304 — Borel Summation, Exact WKB and Direct Monodromy for the Six Painlevé Equations

- **Authors:** Mohamad Alameddine, Sergej Laub, Olivier Marchal
- **arXiv:** `2612.07304`
- **Contribution ID:** `2026-12-08_painleve_borel_gevrey_hamiltonian`

## Formalized Results
Exact zero-float rational verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Singularly perturbed Hamiltonian flow $\hbar \partial_t U = \mathbb J \nabla_U H(U, t; \hbar)$ (`g:eq:ham`) with symplectic matrix $\mathbb J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ obeying $\mathbb J^2 = -I_2$ and $\mathbb J^T = -\mathbb J$.
2. Nondegenerate critical branch $U_0(t)$ ($\nabla_U H_0(U_0(t), t) = 0$, $\det\mathrm{Hess}_U H_0 \ne 0$) and unique order-by-order exact rational recursion determining all formal coefficients $U_n(t)$ for cubic Painlevé-I / quartic anharmonic Hamiltonians $H = \frac{1}{2} p^2 - (\frac{1}{3} q^3 - t q)$ and $H = \frac{1}{2} p^2 + \frac{1}{2} q^2 + \frac{1}{4} q^4 - t q$.
3. Exact series-residual annihilation through $O(\hbar^{12})$ in $\mathbb Q$ and Gevrey-1 factorial growth envelope $\|U_n\| \le M A^n n!$ (`g:eq:gevrey`).
4. Borel transform factorial division canceling $n!$ into geometric convergence on analytic strips.
