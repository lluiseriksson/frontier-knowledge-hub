# Non-Archimedean Uniformization of Fake Quadrics & Arithmetic Cube Complexes (arXiv:2611.37261)

- **Source:** Mendel & Alina Vdovina, *Non-archimedean uniformization of fake quadrics*, [arXiv:2611.37261](https://arxiv.org/abs/2611.37261).
- **Domain:** Algebraic Geometry / Arithmetic Lattices & Bruhat-Tits Complexes

## Core Technical Mechanism
1. **Euler Vertex-Count Identity (`lem:euler-vertex-count`):** For any lattice `\Gamma <= G_s` acting freely on the vertices of the product of Bruhat-Tits trees `T_s`, cube-incidence double counting yields `chi(Gamma) = V_Gamma * prod_{p | s} (1 - N(p)) / 2`, where `V_Gamma = |X_Gamma^{(0)}|`.
2. **Classification of `chi = 1` Lattices in Rank 2 (`thm:C`):** When `omega(s) = 2`, the Diophantine equation `V_Gamma * (N(p) - 1) * (N(q) - 1) = 4` has exactly four positive solutions `(3,3,1)`, `(2,3,2)`, `(2,2,4)`, `(2,5,1)`. Parity of `(V_Gamma * (N(p) + 1))` when `N(p) != N(q)` rules out `(2,5,1)` since `1 * 3 = 3` is odd, forcing an edge inversion (torsion).
3. **Hereditary Order Volume Progression (`sec:qsqrt33`, `eq:psi-euler-bound`):** Over `Q(sqrt(33))` with `s = 2 O_K`, passing from maximal order `O_K` (`chi = 1/16`) to hereditary levels `p_3` (`N=3`), `p_11` (`N=11`), and `p_3 p_11` scales Euler characteristic by `(N(l) + 1)/2` (`2`, `6`, `12`) giving `1/8`, `3/8`, and `3/4`.
4. **Infinite Family over `Q(sqrt(5))` (`thm:family-qsqrt5`, `cor:family-qsqrt5`):** For every prime `p == 1 (mod 5)`, pulling back a complement of `O^x/O_K^x` in `PGL_2(F_5)` produces a 1-vertex (`V_Gamma = 1`) torsion-free lattice with `chi(Gamma) = ((p-1)/2)^2 = (p-1)^2 / 4`.

## Files
- `verify_fake_quadrics_nonarchimedean.py`: zero-float exact rational verification of the Euler vertex-count binomial cancellation, Diophantine enumeration of `(N(p), N(q), V_Gamma)` solutions for `chi=1`, `Q(sqrt(33))` hereditary index scaling, and `Q(sqrt(5))` infinite family invariants.
- `FakeQuadricsNonarchimedean.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
