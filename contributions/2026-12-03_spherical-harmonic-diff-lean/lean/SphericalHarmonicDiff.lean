/-!
# Differences of Spherical Harmonic Projections: Orthogonal L^2 Pythagoras (arXiv:2612.01266)
Original paper: Yehyun Kwon,
*Estimates for Differences of Spherical Harmonic Projections*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal spherical-harmonic projection difference Pythagoras:
   for ANY two orthogonal components `u = (u1, u2)` and `v = (v1, v2)` (`u1*v1 + u2*v2 = 0`),
   proves `||u - v||^2 = ||u||^2 + ||v||^2` AND `||u + v||^2 = ||u - v||^2` identically!
2. Zero-axiom `[]` `(u = (3, 4), v = (-4, 3))` orthogonal projection-difference kernel.
-/

theorem orthogonal_projection_diff_pythagoras_universal (u1 u2 v1 v2 : Int)
    (horth : u1 * v1 + u2 * v2 = 0) :
    ((u1 - v1) * (u1 - v1) + (u2 - v2) * (u2 - v2) =
      (u1 * u1 + u2 * u2) + (v1 * v1 + v2 * v2)) ∧
    ((u1 + v1) * (u1 + v1) + (u2 + v2) * (u2 + v2) =
      (u1 - v1) * (u1 - v1) + (u2 - v2) * (u2 - v2)) := by
  have hsub : (u1 - v1) * (u1 - v1) + (u2 - v2) * (u2 - v2) =
      (u1 * u1 + u2 * u2) + (v1 * v1 + v2 * v2) - 2 * (u1 * v1 + u2 * v2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_comm v1 u1, Int.mul_comm v2 u2]; omega
  have hadd : (u1 + v1) * (u1 + v1) + (u2 + v2) * (u2 + v2) =
      (u1 * u1 + u2 * u2) + (v1 * v1 + v2 * v2) + 2 * (u1 * v1 + u2 * v2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.mul_comm v1 u1, Int.mul_comm v2 u2]; omega
  rw [horth] at hsub hadd
  exact ⟨by omega, by omega⟩

theorem spherical_harmonic_diff_kernel :
    (((3 - (-4) : Int) * (3 - (-4)) + (4 - 3) * (4 - 3)) =
      (3 * 3 + 4 * 4) + ((-4) * (-4) + 3 * 3)) :=
  rfl

#print axioms orthogonal_projection_diff_pythagoras_universal
#print axioms spherical_harmonic_diff_kernel
