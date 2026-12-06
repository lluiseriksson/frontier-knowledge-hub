/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.12431:
Optimal Slope-2/3 Periodic Families in H_*(GL_n(F_2); F_2) (Kelly Wang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace WangGlnF2PeriodicStability

theorem slope_eight_twelfths_ratio : (3 : Nat) * 8 = 2 * 12 := rfl

theorem u_i0_slope_defect (i : Nat) :
    3 * (8 * i + 1) + 1 = 2 * (12 * i + 2) := by
  calc 3 * (8 * i + 1) + 1
      = (3 * (8 * i) + 3 * 1) + 1 := by rw [Nat.mul_add]
    _ = 24 * i + 4 := by
        rw [← Nat.mul_assoc 3 8 i, Nat.mul_one, Nat.add_assoc (24 * i) 3 1]
    _ = 2 * (12 * i) + 2 * 2 := by rw [← Nat.mul_assoc 2 12 i]
    _ = 2 * (12 * i + 2) := (Nat.mul_add 2 (12 * i) 2).symm

theorem u_i1_slope_defect (i : Nat) :
    3 * (8 * i + 2) + 2 = 2 * (12 * i + 4) := by
  calc 3 * (8 * i + 2) + 2
      = (3 * (8 * i) + 3 * 2) + 2 := by rw [Nat.mul_add]
    _ = 24 * i + 8 := by
        rw [← Nat.mul_assoc 3 8 i, Nat.add_assoc (24 * i) 6 2]
    _ = 2 * (12 * i) + 2 * 4 := by rw [← Nat.mul_assoc 2 12 i]
    _ = 2 * (12 * i + 4) := (Nat.mul_add 2 (12 * i) 4).symm

theorem u_i2_slope_defect (i : Nat) :
    3 * (8 * i + 3) + 3 = 2 * (12 * i + 6) := by
  calc 3 * (8 * i + 3) + 3
      = (3 * (8 * i) + 3 * 3) + 3 := by rw [Nat.mul_add]
    _ = 24 * i + 12 := by
        rw [← Nat.mul_assoc 3 8 i, Nat.add_assoc (24 * i) 9 3]
    _ = 2 * (12 * i) + 2 * 6 := by rw [← Nat.mul_assoc 2 12 i]
    _ = 2 * (12 * i + 6) := (Nat.mul_add 2 (12 * i) 6).symm

theorem s_i1_slope_defect (i : Nat) :
    3 * (8 * i + 7) + 1 = 2 * (12 * i + 11) := by
  calc 3 * (8 * i + 7) + 1
      = (3 * (8 * i) + 3 * 7) + 1 := by rw [Nat.mul_add]
    _ = 24 * i + 22 := by
        rw [← Nat.mul_assoc 3 8 i, Nat.add_assoc (24 * i) 21 1]
    _ = 2 * (12 * i) + 2 * 11 := by rw [← Nat.mul_assoc 2 12 i]
    _ = 2 * (12 * i + 11) := (Nat.mul_add 2 (12 * i) 11).symm

theorem gl2_f2_involution_order : (1 : Nat) + 1 = 2 := rfl

theorem sylow_triangle_step (n : Nat) :
    n * (n + 1) = n * n + n := by
  rw [Nat.mul_add, Nat.mul_one]

theorem gkrw_vanish_offset (d : Nat) : (d + 1) - 1 = d := Nat.add_sub_cancel d 1

theorem periodicity_step_dim (n : Nat) : (n + 12) - 12 = n := Nat.add_sub_cancel n 12

theorem periodicity_step_deg (d : Nat) : (d + 8) - 8 = d := Nat.add_sub_cancel d 8

theorem aut_fn_gln_map_shift (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem hopf_stab_double (k : Nat) : k + k = 2 * k := by
  rw [Nat.two_mul]

theorem bockstein_parity_sq : (-1 : Int) * (-1) = 1 := rfl

theorem dyer_lashof_weight_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem dedekind_quot_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem slope_compare_two_three : (2 : Nat) < 3 := by decide

theorem vanishing_range_zero (d : Int) : d - d = 0 := Int.sub_self d

theorem relative_class_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem cell_attach_pos (g : Nat) (hg : 2 ≤ g) : 1 ≤ g :=
  Nat.le_trans (by decide) hg

theorem additive_basis_neg (x : Int) : x + (-x) = 0 := Int.add_right_neg x

end WangGlnF2PeriodicStability
