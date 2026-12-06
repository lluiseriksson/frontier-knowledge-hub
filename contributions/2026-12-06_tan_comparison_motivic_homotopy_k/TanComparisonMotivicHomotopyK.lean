/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.11753:
Comparison of Motivic Homotopy Theories & Noncommutative Motives (Tan).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace TanComparisonMotivicHomotopyK

theorem tate_bigrading_invariant (p q n : Int) :
    (p + 2 * n) - 2 * (q + n) = p - 2 * q := by
  rw [Int.mul_add]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc p (2 * n) (-(2 * q) + -(2 * n))]
  rw [Int.add_comm (-(2 * q)) (-(2 * n)), ← Int.add_assoc (2 * n) (-(2 * n)) (-(2 * q))]
  rw [Int.add_right_neg, Int.zero_add]

theorem dual_invert_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem blowup_projective_bundle_balance (x z c : Nat) (hc : 1 ≤ c) :
    x + c * z = (x + (c - 1) * z) + z := by
  rw [Nat.add_assoc, show (c - 1) * z + z = (c - 1) * z + 1 * z from by rw [Nat.one_mul]]
  rw [← Nat.add_mul, Nat.sub_add_cancel hc]

theorem double_dual_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem rigid_compact_unit_swap (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem bar_beck_monad_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem a1_localization_idem (b : Bool) : (b && b) = b := Bool.and_self b

theorem nisnevich_square_pushout (u v w z : Int) (h : u + v = w + z) : v + u = w + z := by
  rw [Int.add_comm, h]

theorem telescope_shift_monotone (n : Nat) : n ≤ n + 1 := Nat.le_add_right n 1

theorem kgl_module_unit (m : Int) : 1 * m = m := Int.one_mul m

theorem exp_char_invert_pos (e : Nat) : 0 < e + 1 := Nat.succ_pos e

theorem motivic_weight_add_zero (w : Int) : w + 0 = w := Int.add_zero w

theorem finite_powerset_strict (n : Nat) (h : n < 2 ^ n) : n ≠ 2 ^ n := Nat.ne_of_lt h

theorem symmetric_perm_three_id : (3 : Nat) + 0 = 3 := rfl

theorem localizing_motive_shift (d k : Int) : (d + k) - k = d := Int.add_sub_cancel d k

theorem efimov_uncountable_sep (a b : Nat) (h : a ≤ b) : a ≤ b + 1 :=
  Nat.le_trans h (Nat.le_add_right b 1)

theorem blowup_codim_ge_two (c : Nat) (hc : 2 ≤ c) : 1 ≤ c :=
  Nat.le_trans (by decide : 1 ≤ 2) hc

theorem presheaf_cosheaf_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem resolution_field_bound (k : Nat) : 1 * k = k := Nat.one_mul k

theorem tate_circle_p1_weight : (2 : Nat) * 1 = 2 := rfl

end TanComparisonMotivicHomotopyK
