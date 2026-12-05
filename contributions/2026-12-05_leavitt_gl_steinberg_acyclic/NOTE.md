# General Linear and Steinberg Groups over the Leavitt Algebra `L_{F_2}(1,2)` (arXiv:2609.08428)

- **Author:** Huynh Viet Khanh (HCMC University of Education)
- **Core Results:**
  - **Integral Acyclicity at Every Finite Rank (`H_n(GL_r(R), Z) = 0`):** For `R = L_{F_2}(1,2)`, proves `H_n(GL_r(R), Z) = 0` for all `n > 0` and every `r >= 1`, using the stabilization endomorphism `c(u) = e u e^* + f f^*` (both locally nilpotent via Ara-Brustenga-Cortiñas `K(R) ~= cofib(-1: K(F_2) -> K(F_2))` and idempotent up to inner conjugation), ordered frame complexes, simultaneous right multipliers, and Quillen finite-field weight spectral sequences.
  - **Unstable Steinberg Isomorphism (`St_r(R) ~= GL_r(R)` for `r >= 3`):** Proves `phi_r: St_r(R) -> GL_r(R)` is an isomorphism for every `r >= 3` via simple connectivity of the frame complex in rank 4, Brown's presentation, and Voronetsky refinement.
  - **Explicit Finite Presentation of `R^x`:** Applies Krstić-McCool at rank `5` (`m = 194 > 3*4^3 + 1 = 193`, `20*(4^{195}-1)/3` generators and explicit `120` Leavitt relations `L_1..L_6` alongside Steinberg commutators).
- **Verification:** `verify_leavitt_gl_steinberg_acyclic.py` + `LeavittGlSteinbergAcyclic.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).