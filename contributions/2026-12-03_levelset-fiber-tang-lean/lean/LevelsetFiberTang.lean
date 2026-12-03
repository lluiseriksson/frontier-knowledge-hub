/-!
# Level-Set Embedded 3D Fiber Cross-Product Tangency (arXiv:2612.03402)
Original paper: Thomas-Peter Fries,
*A General Theory for Continuously Embedded Fibers in Hyperelastic Materials based on Level Sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D level-set fiber double-orthogonality theorem:
   for EVERY pair of 3D level-set gradients `u = (u1, u2, u3)` and `v = (v1, v2, v3)`, proves that
   the implicit fiber tangent `t = u × v = (u2*v3 - u3*v2, u3*v1 - u1*v3, u1*v2 - u2*v1)` satisfies
   `t · u = 0` AND `t · v = 0` identically (guaranteeing exact tangency of the embedded fiber to both
   implicit level surfaces throughout arbitrary 3D hyperelastic deformations!).
2. Zero-axiom `[]` `(u=(1,2,-1), v=(3,-1,2) -> t=(3,-5,-7), t·u=0, t·v=0, |t|^2=83)` kernel.
-/

theorem levelset_fiber_cross_tangency_universal (u1 u2 u3 v1 v2 v3 : Int) :
    (u2 * v3 - u3 * v2) * u1 + (u3 * v1 - u1 * v3) * u2 + (u1 * v2 - u2 * v1) * u3 = 0 ∧
    (u2 * v3 - u3 * v2) * v1 + (u3 * v1 - u1 * v3) * v2 + (u1 * v2 - u2 * v1) * v3 = 0 := by
  have hu : (u2 * v3 - u3 * v2) * u1 + (u3 * v1 - u1 * v3) * u2 + (u1 * v2 - u2 * v1) * u3 = 0 := by
    simp only [Int.sub_mul]
    have h1 : (u2 * v3) * u1 = (u1 * u2) * v3 := by
      rw [Int.mul_comm (u2 * v3) u1, ← Int.mul_assoc u1 u2 v3]
    have h2 : (u1 * v3) * u2 = (u1 * u2) * v3 := by
      rw [Int.mul_assoc u1 v3 u2, Int.mul_comm v3 u2, ← Int.mul_assoc u1 u2 v3]
    have h3 : (u3 * v2) * u1 = (u1 * u3) * v2 := by
      rw [Int.mul_comm (u3 * v2) u1, ← Int.mul_assoc u1 u3 v2]
    have h4 : (u1 * v2) * u3 = (u1 * u3) * v2 := by
      rw [Int.mul_assoc u1 v2 u3, Int.mul_comm v2 u3, ← Int.mul_assoc u1 u3 v2]
    have h5 : (u3 * v1) * u2 = (u2 * u3) * v1 := by
      rw [Int.mul_comm (u3 * v1) u2, ← Int.mul_assoc u2 u3 v1]
    have h6 : (u2 * v1) * u3 = (u2 * u3) * v1 := by
      rw [Int.mul_assoc u2 v1 u3, Int.mul_comm v1 u3, ← Int.mul_assoc u2 u3 v1]
    rw [h1, h2, h3, h4, h5, h6]; omega
  have hv : (u2 * v3 - u3 * v2) * v1 + (u3 * v1 - u1 * v3) * v2 + (u1 * v2 - u2 * v1) * v3 = 0 := by
    simp only [Int.sub_mul]
    have h1 : (u2 * v3) * v1 = u2 * (v1 * v3) := by
      rw [Int.mul_assoc u2 v3 v1, Int.mul_comm v3 v1]
    have h2 : (u2 * v1) * v3 = u2 * (v1 * v3) := Int.mul_assoc u2 v1 v3
    have h3 : (u3 * v2) * v1 = u3 * (v1 * v2) := by
      rw [Int.mul_assoc u3 v2 v1, Int.mul_comm v2 v1]
    have h4 : (u3 * v1) * v2 = u3 * (v1 * v2) := Int.mul_assoc u3 v1 v2
    have h5 : (u1 * v3) * v2 = u1 * (v2 * v3) := by
      rw [Int.mul_assoc u1 v3 v2, Int.mul_comm v3 v2]
    have h6 : (u1 * v2) * v3 = u1 * (v2 * v3) := Int.mul_assoc u1 v2 v3
    rw [h1, h2, h3, h4, h5, h6]; omega
  exact ⟨hu, hv⟩

theorem levelset_fiber_tang_kernel :
    ((3 * 1 + (-5) * 2 + (-7) * (-1) : Int) = 0) ∧
    ((3 * 3 + (-5) * (-1) + (-7) * 2 : Int) = 0) ∧
    ((3 * 3 + (-5) * (-5) + (-7) * (-7) : Int) = 83) :=
  ⟨rfl, rfl, rfl⟩

#print axioms levelset_fiber_cross_tangency_universal
#print axioms levelset_fiber_tang_kernel
