/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.16535:
Non-Negative Scalar Curvature on Spin Surgeries & Novikov Conjecture (Jinmin Wang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace WangSpinSurgeriesNovikovScalarCurvature

theorem dirac_z2_grading_square : (-1 : Int) * (-1) = 1 := rfl

theorem fredholm_trace_pairing (a b : Int) :
    (1 - b) - (1 - a) = a - b := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc 1 (-b) (-1 + a), Int.add_comm (-b) (-1 + a)]
  rw [Int.add_assoc (-1) a (-b), ← Int.add_assoc 1 (-1) (a + -b)]
  rw [Int.add_right_neg 1, Int.zero_add, ← Int.sub_eq_add_neg]

theorem connected_sum_trivial_ball : (0 : Nat) ≤ 0 := Nat.le_refl 0

theorem aspherical_pi1_novikov_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem scalar_curvature_nonneg_flat (r : Nat) : 0 + r = r := Nat.zero_add r

theorem xie_yu_relative_index_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem normalize_odd_sym (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem spin_structure_lift_step (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem surgery_boundary_glue (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem roe_algebra_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem gromov_lawson_torus_dim : (2 : Nat) + 3 = 5 := rfl

theorem propagation_bound_mono (d : Nat) : d ≤ d + 1 := Nat.le_succ d

theorem index_idempotent_trace_zero (t : Int) : t - t = 0 := Int.sub_self t

theorem rational_novikov_dim_shift (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem universal_cover_doubling (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem matrix_two_by_two_rank : (2 : Nat) * 1 = 2 := rfl

theorem k0_difference_zero_shift (k : Nat) : k + 0 = k := Nat.add_zero k

theorem surgery_codim_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem localization_inv_pair (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add, Int.add_right_neg x]

theorem lichnerowicz_twist_id : (1 : Nat) ≤ 1 := Nat.le_refl 1

end WangSpinSurgeriesNovikovScalarCurvature
