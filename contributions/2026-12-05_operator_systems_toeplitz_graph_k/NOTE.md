# K-Theoretic Invariants of Toeplitz, Fejér-Riesz, and Graph Operator Systems (arXiv:2609.40028)

- **Author:** Walter D. van Suijlekom
- **Core Results:**
  - **Finite-Interval `K_1` Winding for Fejér-Riesz Systems (`Thm thm:FR-K1`, `Thm thm:FR`):** Shows `K_0(T_n) ~= Z` and `K_0(FR_n) ~= Z` match their `C^*`-envelopes (`M_n(C)` and `C(S^1)`), whereas the `K_1`-invariant `V_1(FR_n, m) ~= {-m(n-1), ..., m(n-1)}` captures strictly finite Fourier-truncated winding numbers (unlike `V_1(C(S^1), m) ~= Z`) via degree `2n - 2` matrix polynomial zero counting.
  - **All Graph / Tolerance Operator Systems (`Thm thm:tol`, `Lem lma:tol-aux2`):** Uses continuous Schur-complement determinant-preserving homotopies `a_t` to classify all path components of `H(E(R), m)` (`prod_{K} (|K| m + 1)` components labeled by matrix signatures) and proves `K_0(E(R)) ~= K_0(C^*_env(E(R))) ~= Z^{|K|}`.
- **Verification:** `verify_operator_systems_toeplitz_graph_k.py` + `OperatorSystemsToeplitzGraphK.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
