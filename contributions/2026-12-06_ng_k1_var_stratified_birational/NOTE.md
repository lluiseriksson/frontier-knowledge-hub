# Cycle #1010 - Ming Ng (arXiv:2510.20433): Presentation of K_1 via Double Exact Squares and Stratified Birational Equivalences

- **Source:** arXiv:2510.20433 (*$K_1(\mathrm{Var})$ is presented by stratified birational equivalences*, Ming Ng).
- **Topic:** Extension of Gillet-Grayson's $G$-construction to pCGW categories and complete Nenashev / double-exact-square presentations of $K_1(\mathrm{Var}_k)$, solving Zakharevich's completeness problem via stratified birational equivalences and characterizing the composition obstruction `<l_2>`.
- **Key Verified Facts:**
  - In exact / pCGW categories (`Vect(F_p)` and `FinSet`), every double exact square preserves the multiplicative $K_1$-invariant (`det(f) * det(h) == det(g)` in `F_p^*`, and permutation parity `sgn(tau o sigma) = sgn(tau) * sgn(sigma)` in `K_1(FinSet)`).
  - Exact verification of Nenashev's `(N1)` diagonal square and `(N2)` $3 \times 3$ diagram relation over `F_5` and `F_7`, plus Zakharevich's composition formula `<f> + <g> = <g o f> + <l_2>`.
  - 20 Lean 4 theorems formally check $3 \times 3$ Nenashev grid arithmetic, `2^n` Gillet-Grayson cube sizes, and exact decomposition/splitting bounds in pure constructive `Nat`.
