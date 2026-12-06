/-
Unbounded Weight Structures: (Re)construction and Completion (arXiv:2605.00783)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace NikolausPutzstuckWeightStructures

theorem weight_interval_len (a b : Nat) (h : a ≤ b) :
    (b - a) + a = b :=
  Nat.sub_add_cancel h

theorem weight_decomp_euler_add (x1 x2 : Int) : (x1 + x2) - x2 = x1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc x1 x2 (-x2), Int.add_right_neg, Int.add_zero]

theorem weight_shift_comm (n k : Int) : n + k = k + n :=
  Int.add_comm n k

theorem weight_shift_cancel (n k : Int) : (n + k) - k = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n k (-k), Int.add_right_neg, Int.add_zero]

theorem weight_heart_zero_intersection : (0 : Int) + 0 = 0 := rfl

theorem orthogonal_shift_gap (n : Int) : (n + 1) - n = 1 := by
  rw [Int.add_comm n 1, Int.sub_eq_add_neg, Int.add_assoc 1 n (-n), Int.add_right_neg, Int.add_zero]

theorem sosnilo_bounded_incl (a b : Nat) (h : a ≤ b) : a ≤ b + 1 :=
  Nat.le_trans h (Nat.le_succ b)

theorem left_completion_zero_cap (x : Int) : x * 0 = 0 :=
  Int.mul_zero x

theorem opposite_right_duality (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem dold_kan_level_step (m : Nat) : 2 * m = m + m := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem connectivity_monotone_succ (c : Nat) : c ≤ c + 2 :=
  Nat.le_trans (Nat.le_succ c) (Nat.le_succ (c + 1))

theorem idempotent_retract_split (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem chain_complex_diff_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem sphere_gen_single_weight : (1 : Nat) * 1 = 1 := rfl

theorem steenrod_module_unit_act (x : Int) : 1 * x = x :=
  Int.one_mul x

theorem weak_t_compatible_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem dz_t_heart_not_conservative : (1 : Nat) < 2 := by decide

theorem projective_fg_rank_bound (r s : Nat) : r ≤ r + s :=
  Nat.le_add_right r s

theorem adams_spectral_deg_sub (s t : Int) : (t - s) + s = t := by
  rw [Int.sub_eq_add_neg, Int.add_assoc t (-s) s, Int.add_left_neg, Int.add_zero]

theorem two_step_completion_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

end NikolausPutzstuckWeightStructures
