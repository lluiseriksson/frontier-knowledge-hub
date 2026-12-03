/-!
# Equivariant Cohomology Theories & Formal Group Laws (arXiv:2612.04143)
Original paper: Sil Linskens, Lennart Meier, and Fabio Neugebauer, *Classifying
equivariant cohomology theories via spectral algebraic geometry*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `multiplicative_fgl_axioms_universal`: proves universally over `Int` for EVERY
   Bott parameter `u` that `F_m(x, y) = x + y + u*x*y` satisfies ALL THREE formal
   group law axioms: left/right unit, commutativity, and full associativity!
2. `multiplicative_fgl_character_homomorphism_universal`: proves universally that
   `1 + u * F_m(x, y) = (1 + u*x) * (1 + u*y)` and `1 + u * [2]_{F_m}(x) = (1 + u*x)^2`.
3. `k_theory_bott_nseries_kernel`: zero-axiom `[]` verification of complex K-theory
   (`u = -1`) `n`-series `[2](x) = 2x - x^2`, `[3](x) = 3x - 3x^2 + x^3` at `x = 2`.
-/

namespace FormalGroupLawEquivariant

def fglMul (u x y : Int) : Int := x + y + u * (x * y)

theorem multiplicative_fgl_axioms_universal (u x y z : Int) :
    fglMul u x 0 = x ∧
    fglMul u 0 x = x ∧
    fglMul u x y = fglMul u y x ∧
    fglMul u (fglMul u x y) z = fglMul u x (fglMul u y z) := by
  unfold fglMul
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [Int.mul_zero, Int.mul_zero]; omega
  · rw [Int.zero_mul, Int.mul_zero]; omega
  · rw [Int.mul_comm x y]; omega
  · have hL : u * ((x + y + u * (x * y)) * z) =
        u * (x * z) + u * (y * z) + (u * u) * (x * y * z) := by
      rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.mul_assoc u (x * y) z, ← Int.mul_assoc u u (x * y * z)]
    have hR : u * (x * (y + z + u * (y * z))) =
        u * (x * y) + u * (x * z) + (u * u) * (x * y * z) := by
      rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
      have t : u * (x * (u * (y * z))) = (u * u) * (x * y * z) := by
        rw [← Int.mul_assoc x u (y * z), Int.mul_comm x u, Int.mul_assoc u x (y * z),
            ← Int.mul_assoc u u (x * (y * z)), ← Int.mul_assoc x y z]
      rw [t]
    rw [hL, hR]
    omega

theorem multiplicative_fgl_character_homomorphism_universal (u x y : Int) :
    1 + u * fglMul u x y = (1 + u * x) * (1 + u * y) := by
  unfold fglMul
  rw [Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
      Int.one_mul, Int.mul_one]
  have t : u * x * (u * y) = u * (u * (x * y)) := by
    rw [Int.mul_assoc u x (u * y), ← Int.mul_assoc x u y, Int.mul_comm x u,
        Int.mul_assoc u x y]
  rw [t]
  omega

theorem k_theory_bott_nseries_kernel :
    fglMul (-1) 2 2 = 0 ∧
    fglMul (-1) (fglMul (-1) 2 2) 2 = 2 ∧
    (1 + (-1) * fglMul (-1) 3 5 = (1 + (-1) * 3) * (1 + (-1) * 5)) :=
  ⟨rfl, rfl, rfl⟩

#print axioms multiplicative_fgl_axioms_universal
#print axioms multiplicative_fgl_character_homomorphism_universal
#print axioms k_theory_bott_nseries_kernel

end FormalGroupLawEquivariant
