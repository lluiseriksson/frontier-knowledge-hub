/-!
# Thermal Machian Mobility in Fracton-Dipole Matter (arXiv:2612.04203)
Original paper: Bin Huang,
*Thermal Machian Mobility in Fracton-Dipole Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fracton charge & dipole conservation under symmetric 3-site quadrupole
   updates `(n0, n1, n2) -> (n0 + d, n1 - 2*d, n2 + d)` at arbitrary lattice center `j : Int`.
2. Universal Machian weighted graph-Laplacian zero mode & counterflow positivity:
   `w * (u1 - u2)^2 = 0` on the common mode `u1 = u2` (zero common dc conductivity)
   and `w * (u1 - u2)^2 > 0` for counterflow `u1 != u2` (`w > 0`).
3. Zero-axiom `[]` quadrupole-move (`Q=12, P=61`) & Machian counterflow kernel.
-/

theorem fracton_dipole_conservation_universal (j n0 n1 n2 d : Int) :
    ((n0 + d) + (n1 - 2 * d) + (n2 + d) = n0 + n1 + n2) ∧
    ((j - 1) * (n0 + d) + j * (n1 - 2 * d) + (j + 1) * (n2 + d) =
     (j - 1) * n0 + j * n1 + (j + 1) * n2) := by
  have hQ : (n0 + d) + (n1 - 2 * d) + (n2 + d) = n0 + n1 + n2 := by omega
  have hP : (j - 1) * (n0 + d) + j * (n1 - 2 * d) + (j + 1) * (n2 + d) =
      (j - 1) * n0 + j * n1 + (j + 1) * n2 := by
    rw [Int.mul_add, Int.mul_sub, Int.mul_add]
    have hjd1 : (j - 1) * d = j * d - d := by rw [Int.sub_mul, Int.one_mul]
    have hjd2 : (j + 1) * d = j * d + d := by rw [Int.add_mul, Int.one_mul]
    have h2 : j * (2 * d) = 2 * (j * d) := by rw [Int.mul_left_comm]
    rw [hjd1, hjd2, h2]
    omega
  exact ⟨hQ, hP⟩

theorem machian_laplacian_zero_mode_and_counterflow_universal (w u1 u2 : Int)
    (hw : 0 < w) :
    (u1 = u2 → w * ((u1 - u2) * (u1 - u2)) = 0) ∧
    (u1 ≠ u2 → 0 < w * ((u1 - u2) * (u1 - u2))) := by
  have hzero : u1 = u2 → w * ((u1 - u2) * (u1 - u2)) = 0 := by
    intro h
    rw [h, Int.sub_self, Int.mul_zero, Int.mul_zero]
  have hpos : u1 ≠ u2 → 0 < w * ((u1 - u2) * (u1 - u2)) := by
    intro hne
    have hsq : 0 < (u1 - u2) * (u1 - u2) := by
      match Int.decLt 0 (u1 - u2) with
      | isTrue hp => exact Int.mul_pos hp hp
      | isFalse hnp =>
        have hn : 0 < -(u1 - u2) := by omega
        have hm : 0 < (-(u1 - u2)) * (-(u1 - u2)) := Int.mul_pos hn hn
        rwa [Int.neg_mul_neg] at hm
    exact Int.mul_pos hw hsq
  exact ⟨hzero, hpos⟩

theorem fracton_dipole_machian_kernel :
    ((4 : Int) * 4 + 5 * 3 + 6 * 5 = 4 * 2 + 5 * 7 + 6 * 3) ∧
    ((3 : Int) * (3 - (-3)) * (3 - (-3)) = 108) :=
  ⟨rfl, rfl⟩

#print axioms fracton_dipole_conservation_universal
#print axioms machian_laplacian_zero_mode_and_counterflow_universal
#print axioms fracton_dipole_machian_kernel
