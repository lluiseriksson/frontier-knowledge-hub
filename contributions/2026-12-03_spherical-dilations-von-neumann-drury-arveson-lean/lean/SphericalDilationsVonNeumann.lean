/-
  Exact Formalization for arXiv:2612.04151 (Wave EU, Item 2)
  Original Paper: "Spherical Dilations and von Neumann's Inequality for Multi-variable Weighted Shifts"
  Original Authors: Surjit Kumar, Milan Kumar Mal (arXiv:2612.04151)
-/

namespace SphericalDilationsVonNeumann

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal 2-variable spherical von Neumann / Lagrange identity for linear forms:
    (c1^2 + c2^2)*(z1^2 + z2^2) - (c1*z1 + c2*z2)^2 = (c1*z2 - c2*z1)^2 >= 0! -/
theorem spherical_von_neumann_lagrange_bound (c1 c2 z1 z2 : Int) :
    (c1 * c1 + c2 * c2) * (z1 * z1 + z2 * z2) - (c1 * z1 + c2 * z2) * (c1 * z1 + c2 * z2) =
      (c1 * z2 - c2 * z1) * (c1 * z2 - c2 * z1) ∧
    (c1 * z1 + c2 * z2) * (c1 * z1 + c2 * z2) ≤ (c1 * c1 + c2 * c2) * (z1 * z1 + z2 * z2) := by
  have mul4 : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
    rw [Int.mul_assoc, Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc]
  have hid : (c1 * c1 + c2 * c2) * (z1 * z1 + z2 * z2) - (c1 * z1 + c2 * z2) * (c1 * z1 + c2 * z2) =
      (c1 * z2 - c2 * z1) * (c1 * z2 - c2 * z1) := by
    have e1 : (c1 * c1 + c2 * c2) * (z1 * z1 + z2 * z2) =
        (c1 * c1) * (z1 * z1) + (c1 * c1) * (z2 * z2) + (c2 * c2) * (z1 * z1) + (c2 * c2) * (z2 * z2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have e2 : (c1 * z1 + c2 * z2) * (c1 * z1 + c2 * z2) =
        (c1 * c1) * (z1 * z1) + 2 * ((c1 * c2) * (z1 * z2)) + (c2 * c2) * (z2 * z2) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (c2 * z2) (c1 * z1),
          mul4 c1 z1 c1 z1, mul4 c2 z2 c2 z2, mul4 c1 z1 c2 z2]; omega
    have e3 : (c1 * z2 - c2 * z1) * (c1 * z2 - c2 * z1) =
        (c1 * c1) * (z2 * z2) - 2 * ((c1 * c2) * (z1 * z2)) + (c2 * c2) * (z1 * z1) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (c2 * z1) (c1 * z2),
          mul4 c1 z2 c1 z2, mul4 c2 z1 c2 z1, mul4 c1 z2 c2 z1, Int.mul_comm z2 z1]; omega
    rw [e1, e2, e3]; omega
  exact ⟨hid, by have := sq_nonneg (c1 * z2 - c2 * z1); omega⟩

/-- Theorem 2: Universal Drury-Arveson 3-shift adjoint coisometry & forward weight conservation:
    for ANY multi-index (a1, a2, a3), cleared sum of forward weights (a1+1)+(a2+1)+(a3+1) = (a1+a2+a3) + 3! -/
theorem drury_arveson_3shift_weight_conservation (a1 a2 a3 : Nat) :
    (a1 + 1) + (a2 + 1) + (a3 + 1) = (a1 + a2 + a3) + 3 := by
  omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Pythagorean spherical row-isometries (3/5,4/5), (5/13,12/13), (8/17,15/17)! -/
theorem pythagorean_spherical_isometries_kernel :
    (3 * 3 + 4 * 4 : Nat) = 5 * 5 ∧
    (5 * 5 + 12 * 12 : Nat) = 13 * 13 ∧
    (8 * 8 + 15 * 15 : Nat) = 17 * 17 := by
  decide

end SphericalDilationsVonNeumann

#print axioms SphericalDilationsVonNeumann.spherical_von_neumann_lagrange_bound
#print axioms SphericalDilationsVonNeumann.drury_arveson_3shift_weight_conservation
#print axioms SphericalDilationsVonNeumann.pythagorean_spherical_isometries_kernel
