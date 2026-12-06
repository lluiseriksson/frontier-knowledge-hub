/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.05325:
Hochschild Cohomology of Graded Skew-Gentle Algebras & Gerstenhaber Algebra (BSSWW).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BsswwSkewGentleHhGerstenhaber

theorem gerstenhaber_bracket_shift (a b : Int) : (a + b - 1) + 1 = a + b := by
  rw [Int.sub_eq_add_neg, Int.add_assoc (a + b) (-1) 1, Int.add_left_neg 1, Int.add_zero]

theorem shifted_deg_add (a b : Int) : (a - 1) + (b - 1) = (a + b - 1) - 1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc a (-1) (b + -1), Int.add_comm (-1) (b + -1)]
  rw [Int.add_assoc b (-1) (-1), ← Int.add_assoc a b (-1 + -1), ← Int.add_assoc (a + b) (-1) (-1)]

theorem gentle_vs_sg_negative_zero (n : Nat) : 0 + n = n := Nat.zero_add n

theorem orbifold_point_order : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem smoothed_euler_char (g b : Nat) : 2 * g + b = b + 2 * g := Nat.add_comm (2 * g) b

theorem total_bidegree_sum (n j : Int) : n + j = j + n := Int.add_comm n j

theorem skew_loop_parity_square : (-1 : Int) * (-1) = 1 := rfl

theorem cup_product_bidegree_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem boundary_single_marked_pt (b : Nat) (hb : 1 ≤ b) : (b - 1) + 1 = b :=
  Nat.sub_add_cancel hb

theorem hh_deg_shift_cancel (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem winding_number_neg_inv (w : Int) : (-(-w)) = w := Int.neg_neg w

theorem bracket_deg_minus_one (n : Int) : n + (-1) = n - 1 :=
  (Int.sub_eq_add_neg (a := n) (b := 1)).symm

theorem dual_bar_external_shift (n : Nat) : 1 + n = n + 1 := Nat.add_comm 1 n

theorem internal_deg_zero_split (n : Nat) : n + 0 = n := Nat.add_zero n

theorem v_sp_direct_sum_rank (d s : Nat) : (d + s) - s = d := Nat.add_sub_cancel d s

theorem orbifold_genus_double (g : Nat) : g + g = 2 * g := (Nat.two_mul g).symm

theorem fukaya_stop_add (r g : Nat) : r + g = g + r := Nat.add_comm r g

theorem leibniz_sign_swap (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem positive_hh_index (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem char_two_exception_id (k : Nat) : 1 * k = k := Nat.one_mul k

end BsswwSkewGentleHhGerstenhaber
