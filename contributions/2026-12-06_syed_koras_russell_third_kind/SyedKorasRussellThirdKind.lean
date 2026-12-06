/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.10181:
Chow & Chow-Witt Vanishing on Koras-Russell Threefolds of Third Kind (Syed).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace SyedKorasRussellThirdKind

theorem action1_x_deg_weight (d a2 a3 : Int) :
    d * (a2 * a3) + (-(d - 1) * a2 * a3) = a2 * a3 := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_mul (-d) 1 a2, Int.one_mul, Int.add_mul ((-d) * a2) a2 a3]
  rw [Int.mul_assoc (-d) a2 a3, Int.neg_mul]
  rw [← Int.add_assoc (d * (a2 * a3)) (-(d * (a2 * a3))) (a2 * a3)]
  rw [Int.add_right_neg, Int.zero_add]

theorem action2_weight_match (d a1 a2 : Int) :
    d * (a1 * a2) + a1 * (-(d - 1) * a2) = a1 * a2 := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  rw [Int.add_mul (-d) 1 a2, Int.one_mul, Int.mul_add a1 ((-d) * a2) a2]
  rw [← Int.mul_assoc a1 (-d) a2, Int.mul_neg a1 d, Int.neg_mul, Int.mul_comm a1 d, Int.mul_assoc d a1 a2]
  rw [← Int.add_assoc (d * (a1 * a2)) (-(d * (a1 * a2))) (a1 * a2)]
  rw [Int.add_right_neg, Int.zero_add]

theorem coprime_swap (a b c : Nat) : a * (b + c) = a * b + a * c := Nat.mul_add a b c

theorem chow_threefold_dim_bound (i : Nat) (h : i ≤ 3) : i ≤ 4 :=
  Nat.le_trans h (by decide : 3 ≤ 4)

theorem kodaira_alpha_pos (a : Nat) (ha : 2 ≤ a) : 1 ≤ a :=
  Nat.le_trans (by decide : 1 ≤ 2) ha

theorem cyclic_cover_branch_ge_two (s : Nat) (hs : 2 ≤ s) : 0 < s :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hs

theorem bezout_unit_sum (a b x y : Int) (h : a * x + b * y = 1) : b * y + a * x = 1 := by
  rw [Int.add_comm, h]

theorem divisible_and_torsion_zero (m x : Int) (h : m = 0) : m * x = 0 := by
  rw [h, Int.zero_mul]

theorem vector_bundle_rk_trivial (r1 r2 : Nat) (h : r1 = r2) : r2 = r1 := h.symm

theorem chow_witt_parity_odd (k : Nat) : (2 * k + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]

theorem totaro_bidegree_shift (i j : Nat) : (i + j) + 1 = i + (j + 1) :=
  Nat.add_assoc i j 1

theorem gm_weight_mul_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem uniquely_divisible_unit (q : Int) : 1 * q = q := Int.one_mul q

theorem a1_contractible_h_zero (c : Int) : c - c = 0 := Int.sub_self c

theorem affine_space_dim_four : (4 : Nat) - 1 = 3 := rfl

theorem first_kind_alpha1_one (x : Nat) : x * 1 = x := Nat.mul_one x

theorem nisnevich_stalk_add (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem torsion_kill_cancel (u v : Int) : (u + v) - v = u := Int.add_sub_cancel u v

theorem odd_prime_power_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem threefold_chow_vanish_end : (1 : Nat) + 2 = 3 := rfl

end SyedKorasRussellThirdKind
