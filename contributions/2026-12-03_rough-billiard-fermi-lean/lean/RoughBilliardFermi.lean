/-!
# Rough-Disk Circular Billiard Fermi Acceleration: Radial vs Tangential Torque (arXiv:2612.00185)
Original paper: Rafael S. Pinto,
*Fermi acceleration of a rough disk in a circular billiard with a breathing, sliding wall*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D circular-billiard angular-momentum invariance & rough-disk torque theorem:
   for position `(x, y)`, momentum `(px, py)`, radial breathing impulse `c * (x, y)`, and
   tangential no-slip impulse `s * (-y, x)`, proves:
   - Purely radial breathing impulse leaves `L_z = x * py - y * px` IDENTICALLY conserved
     (`x * (py + c * y) - y * (px + c * x) = x * py - y * px`, blocking point-particle Fermi acceleration!),
   - Tangential no-slip rough-disk impulse shifts `L_z` by exact `s * (x^2 + y^2)`!
2. Zero-axiom `[]` `(r = (3, 4), s = 1 -> ΔL_z = 25 != 0)` kernel.
-/

theorem circular_billiard_radial_inv_and_tang_torque_universal (x y px py c s : Int) :
    x * (py + c * y) - y * (px + c * x) = x * py - y * px ∧
    (x * (py + s * x) - y * (px - s * y)) - (x * py - y * px) = s * (x * x + y * y) := by
  have hrad : x * (py + c * y) - y * (px + c * x) = x * py - y * px := by
    simp only [Int.mul_add]
    have hc : x * (c * y) = y * (c * x) := by
      rw [Int.mul_left_comm x c y, Int.mul_comm x y, ← Int.mul_left_comm y c x]
    rw [hc]; omega
  have htan : (x * (py + s * x) - y * (px - s * y)) - (x * py - y * px) = s * (x * x + y * y) := by
    simp only [Int.mul_add, Int.mul_sub]
    have hx : x * (s * x) = s * (x * x) := Int.mul_left_comm x s x
    have hy : y * (s * y) = s * (y * y) := Int.mul_left_comm y s y
    rw [hx, hy]; omega
  exact ⟨hrad, htan⟩

theorem rough_billiard_fermi_kernel :
    ((3 * ((-5) + 7 * 4) - 4 * (2 + 7 * 3) : Int) = 3 * (-5) - 4 * 2) ∧
    (((3 * ((-5) + 1 * 3) - 4 * (2 - 1 * 4)) - (3 * (-5) - 4 * 2) : Int) = 25) :=
  ⟨rfl, rfl⟩

#print axioms circular_billiard_radial_inv_and_tang_torque_universal
#print axioms rough_billiard_fermi_kernel
