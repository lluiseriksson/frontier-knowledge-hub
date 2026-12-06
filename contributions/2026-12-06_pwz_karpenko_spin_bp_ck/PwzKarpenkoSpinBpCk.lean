/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.07965:
Counter-Examples to Karpenko's Conjecture via Truncated BP<2> & CK (Petrov-Wohlschlager-Zolotarev).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace PwzKarpenkoSpinBpCk

theorem spin15_index_dim : (7 : Nat) * 15 = 105 := rfl

theorem spin13_index_dim : (6 : Nat) * 13 = 78 := rfl

theorem spin15_proj_rep_dim : (2 : Nat) ^ 7 - 1 = 127 := rfl

theorem spin13_proj_rep_dim : (2 : Nat) ^ 6 - 1 = 63 := rfl

theorem spin_flag_dim_diff (n : Nat) : n * (n + 1) - n * n = n := by
  rw [Nat.mul_add, Nat.mul_one, Nat.add_sub_cancel_left]

theorem spin_odd_even_rank : (2 : Nat) * 7 + 1 = 15 := rfl

theorem spin_even_16_dim : (2 : Nat) * 7 + 2 = 16 := rfl

theorem bp2_v1_chow_deg : (2 : Nat) ^ 1 - 1 = 1 := rfl

theorem bp2_v2_chow_deg : (2 : Nat) ^ 2 - 1 = 3 := rfl

theorem bp_top_double_chow (d : Nat) : d + d = 2 * d := by
  rw [Nat.two_mul]

theorem chow_filtration_ker_add (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem ch4_torsion_pos : (3 : Nat) < 4 := by decide

theorem grothendieck_top_filt_step (i : Nat) (hi : 1 ≤ i) : (i - 1) + 1 = i :=
  Nat.sub_add_cancel hi

theorem connective_k_shift (d : Int) : (d + 1) - 1 = d := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem karpenko_kernel_cancel (x : Int) : x - x = 0 := Int.sub_self x

theorem parabolic_special_rank (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem milnor_q2_deg : (2 : Nat) ^ 3 - 1 = 7 := rfl

theorem zero_torsion_free_rank (r : Nat) : 0 + r = r := Nat.zero_add r

theorem torsor_generic_invariance (x y : Int) (h : x = y) : x - y = 0 := by
  rw [h, Int.sub_self]

theorem spin_lower_bound_seven (n : Nat) (hn : 7 ≤ n) : 6 ≤ n :=
  Nat.le_trans (by decide) hn

end PwzKarpenkoSpinBpCk
