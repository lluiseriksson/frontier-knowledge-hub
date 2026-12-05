# Descent & Decomposability of Degree-8 Exponent-2 Algebras in Characteristic 2 (arXiv:2610.40673)

- **Authors:** Anne Quéguiner-Mathieu (Sorbonne Paris Nord), Jean-Pierre Tignol (UCLouvain)
- **Core Results:**
  - **`Delta` Invariant in Characteristic 2 (`Theorem thm:main`, `Defn def:Delta`):** Extends the Garibaldi-Parimala-Tignol cohomological invariant to characteristic `2` using discriminant `3`-fold Pfister forms `pi(sigma)` (`Srp_sigma = [1, 1] + pi(sigma) + widehat{pi}(sigma)`) inside `overline{I}^3_q(F) / overline{<<F^x>> q_A}`.
  - **Decomposability & Field Descent Obstructions (`thm:Deltanontriv`, `thm:quadesc`, `thm:biquaddesc`):** Produces `delta_{K/F}` for biquaternion descent over quadratic extensions and `delta_{L/F}` for quaternion descent over non-purely-inseparable biquadratic extensions, constructing explicit indecomposable degree-8 exponent-2 division algebras over `k(a_1, a_2)(t_1, t_2, t_3)` contradicting `[AJOR, Thm 4.1(iii)]`.
- **Verification:** `verify_char2_deg8_symplectic_delta.py` + `Char2Deg8SymplecticDelta.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
