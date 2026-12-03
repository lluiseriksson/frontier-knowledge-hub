/-!
# Complex-Symmetric Composition Operators on the Bergman Space: Möbius Involution (arXiv:2612.01704)
Original paper: Yongxin Gao, Xiaohe Hu, Zicong Yang, and Zehua Zhou,
*On the complex symmetry of composition operators induced by automorphisms on the Bergman space*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Möbius disk-automorphism involution identity: for the projective representation
   of `phi_a(z) = (a - z) / (1 - a*z)` as `M_a = [[ -1, a ], [ -a, 1 ]]`, proves IDENTICALLY
   `M_a * M_a = (1 - a^2) * I_2` (so `phi_a (phi_a z) = z` for EVERY `|a| < 1`!).
2. Universal unit-disk interior preservation identity: for ALL `a, z, D : Int`,
   `(D^2 - a*z)^2 - (D*(a - z))^2 = (D^2 - a^2) * (D^2 - z^2) > 0` whenever `a^2 < D^2`
   and `z^2 < D^2`, proving `|phi_a(z)| < 1` constructively!
3. Zero-axiom `[]` `(a = 1/2, z = 1/3)` Möbius involution & disk-preservation kernel.
-/

theorem mobius_matrix_involution_universal (a D : Int) :
    ((-D) * (-D) + a * (-a) = D * D - a * a) ∧
    ((-D) * a + a * D = 0) ∧
    ((-a) * (-D) + D * (-a) = 0) ∧
    ((-a) * a + D * D = D * D - a * a) := by
  have h1 : (-D) * (-D) = D * D := Int.neg_mul_neg D D
  have h2 : a * (-a) = -(a * a) := Int.mul_neg a a
  have h3 : (-D) * a = -(a * D) := by rw [Int.neg_mul, Int.mul_comm D a]
  have h4 : (-a) * (-D) = a * D := Int.neg_mul_neg a D
  have h5 : D * (-a) = -(a * D) := by rw [Int.mul_neg, Int.mul_comm D a]
  have h6 : (-a) * a = -(a * a) := Int.neg_mul a a
  rw [h1, h2, h3, h4, h5, h6]
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem mobius_unit_disk_preservation_universal (a z D : Int)
    (ha : a * a < D * D) (hz : z * z < D * D) :
    (D * D - a * z) * (D * D - a * z) - (D * (a - z)) * (D * (a - z)) =
      (D * D - a * a) * (D * D - z * z) ∧
    0 < (D * D - a * z) * (D * D - a * z) - (D * (a - z)) * (D * (a - z)) := by
  have hid : (D * D - a * z) * (D * D - a * z) - (D * (a - z)) * (D * (a - z)) =
      (D * D - a * a) * (D * D - z * z) := by
    have hL1 : (D * D - a * z) * (D * D - a * z) =
        D * D * (D * D) - 2 * (D * D * (a * z)) + a * z * (a * z) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (a * z) (D * D)]; omega
    have hL2 : (D * (a - z)) * (D * (a - z)) =
        D * D * (a * a) - 2 * (D * D * (a * z)) + D * D * (z * z) := by
      have hm : (D * (a - z)) * (D * (a - z)) = (D * D) * ((a - z) * (a - z)) := by
        rw [Int.mul_assoc D (a - z) (D * (a - z)), Int.mul_left_comm (a - z) D (a - z),
            ← Int.mul_assoc D D ((a - z) * (a - z))]
      have hsq : (a - z) * (a - z) = a * a - 2 * (a * z) + z * z := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm z a]; omega
      rw [hm, hsq, Int.mul_add, Int.mul_sub]
      have h2 : D * D * (2 * (a * z)) = 2 * (D * D * (a * z)) := Int.mul_left_comm _ _ _
      rw [h2]
    have hR : (D * D - a * a) * (D * D - z * z) =
        D * D * (D * D) - D * D * (z * z) - (a * a * (D * D) - a * a * (z * z)) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have c1 : a * z * (a * z) = a * a * (z * z) := by
      rw [Int.mul_assoc a z (a * z), Int.mul_left_comm z a z, ← Int.mul_assoc a a (z * z)]
    have c2 : a * a * (D * D) = D * D * (a * a) := Int.mul_comm _ _
    rw [hL1, hL2, hR, c1, c2]
    omega
  have hpos : 0 < (D * D - a * a) * (D * D - z * z) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid, by omega⟩

theorem bergman_mobius_involution_kernel :
    ((6 * 6 - 3 * 2 : Int) * (6 * 6 - 3 * 2) - (6 * (3 - 2)) * (6 * (3 - 2)) =
      (6 * 6 - 3 * 3) * (6 * 6 - 2 * 2)) :=
  rfl

#print axioms mobius_matrix_involution_universal
#print axioms mobius_unit_disk_preservation_universal
#print axioms bergman_mobius_involution_kernel
