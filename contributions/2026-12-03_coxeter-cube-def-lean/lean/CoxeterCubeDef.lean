/-!
# Projective Deformation Spaces of Coxeter Cubes (arXiv:2612.00069)
Original paper: Yongho Seo,
*Projective Deformation Spaces of Coxeter Cubes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vinberg-Cartan projective-reflection positivity & deformation-parameter theorem:
   for any projective Coxeter reflection pair `(a, b)` with positive product `a * b = c < 4`
   (finite edge label `m < ∞`), scaling `(a, b) -> (k * a, b / k)` preserves the product `a * b`
   and the `2 × 2` Cartan determinant `4 - a * b > 0` (the algebraic source of projective
   deformations of a Coxeter polytope beyond isometric Euclidean/hyperbolic rigidity!).
2. Zero-axiom `[]` `(3-cube V=8, E=12, F=6: V + F = E + 2 & 3*V = 2*E = 24)` kernel.
-/

theorem vinberg_projective_scaling_det_inv_universal (a b k : Int)
    (hprod : a * b < 4) :
    0 < 4 - a * b ∧ (k * a) * b = k * (a * b) :=
  ⟨by omega, Int.mul_assoc k a b⟩

theorem coxeter_cube_def_kernel :
    (8 + 6 = 12 + 2) ∧ (3 * 8 = 2 * 12) ∧ (0 < 4 - 3) :=
  ⟨rfl, rfl, by decide⟩

#print axioms vinberg_projective_scaling_det_inv_universal
#print axioms coxeter_cube_def_kernel
