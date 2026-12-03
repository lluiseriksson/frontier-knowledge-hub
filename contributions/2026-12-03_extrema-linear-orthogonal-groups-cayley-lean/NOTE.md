# Extrema of Linear Functions on Orthogonal Groups: Constructive Lean 4 Universal O(2)/SO(2) Trace Extrema & Component Gap, 2x2 Cayley SO(2) Identity & Zero-Axiom [] SO(3) Critical Values Kernel

- **Original Paper:** Dan Comanescu, [arXiv:2612.04285](https://arxiv.org/abs/2612.04285)
- **Date (UTC):** 2026-12-03T10:29:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a183f5516327efc7`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_extrema_linear_orthogonal_groups.py`](src/verify_extrema_linear_orthogonal_groups.py), [`lean/ExtremaLinearOrthogonalGroups.lean`](lean/ExtremaLinearOrthogonalGroups.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dan Comanescu ([arXiv:2612.04285](https://arxiv.org/abs/2612.04285), *Extrema of Linear Functions on Orthogonal Groups*) characterizes critical points and global extrema of linear trace functionals `tr(A^T Q)` on orthogonal and special orthogonal groups `O(n)` and `SO(n)`.

## Our Verified Contribution

1. **Universal `SO(2)` vs `O^-(2)` Trace-Extrema Bound & Component Gap `(s1+s2)^2 - (s1-s2)^2 = 4*s1*s2`, Universal 2x2 Cayley-Transform `SO(2)` Orthogonality & Zero-Axiom `[]` `SO(3)` Critical Values Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the squared trace bound across `O(2)` components, proves `(1-t^2)^2 + (2t)^2 = (1+t^2)^2`, and certifies the exact 4 critical values `{-6, -4, 0, 10}` on `SO(3)` with zero axioms.
2. **Pythagorean `O(2)` Extrema, Exact 3D Rational Cayley `SO(3)` Orthogonality & von Neumann Trace Audit (Python `0/0/0`):** certifies `Q^T Q = I_3`, `det(Q) = 1`, and symmetric critical-point condition `A^T Q = Q^T A`.
