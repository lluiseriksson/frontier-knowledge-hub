# Cycle #1033 - Guo-Wang-Zhang (arXiv:2509.23380): Relative Higher Index Theory and Positive Scalar Curvature at Infinity

- **Source:** arXiv:2509.23380 (*Relative higher index theory on quotients of Roe algebras and positive scalar curvature at infinity*, Liang Guo, Qin Wang & Chen Zhang).
- **Topic:** Employs quotients of Roe algebras modulo geometric and ghostly ideals ($C^*_{Y,\infty}(X) = C^*(X)/I_G(Y)$ and $C^*_{\max, Y, \infty}(X) = C^*_{\max}(X)/C^*_{\max}(X, Y)$) as refined higher index containers for obstructions to uniformly positive scalar curvature outside $\mathrm{Pen}(Y, R)$, proves the relative coarse Baum-Connes conjecture for spaces admitting relative fibred coarse embeddings into Hilbert space (and relative Novikov for $\ell^p$ / Hadamard), and deduces the maximal coarse Baum-Connes conjecture for products of expander-type spaces.
- **Key Verified Facts:**
  - Exact integer finite-propagation matrix composition check ($A$ of propagation $r_1$, $B$ of propagation $r_2 \implies AB$ of propagation $\le r_1 + r_2$) on path and cycle metric spaces ($N \in \{10, 14\}$).
  - Exact integer Gershgorin / spectral-gap Lichnerowicz positivity check $L + \kappa_{\min} I \succ 0$ showing uniform scalar curvature $\kappa \ge \varepsilon_0 > 0$ forces strict positive definiteness and vanishing index modulo $C^*(M, Y)$.
  - 20 Lean 4 theorems verify coarse propagation additivity $r_1 + r_2$, Lichnerowicz gap bounds, and six-term exact sequence vanishing $\pi_* \circ i_* = 0$ in pure constructive `Nat`.
