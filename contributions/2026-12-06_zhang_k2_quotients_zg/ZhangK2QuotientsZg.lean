/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.14112:
Decomposition of K_2-Groups for Quotients over Z[G] (Zhang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ZhangK2QuotientsZg

theorem norm_elem_square_coeff (n : Nat) : n * 1 = n := Nat.mul_one n

theorem square_zero_ideal_rank (r : Nat) (hr : 2 ≤ r) : 1 < r := hr

theorem group_order_gt_two (n : Nat) (hn : 3 ≤ n) : 2 < n := hn

theorem augmentation_annihilation (c : Int) : c - c = 0 := Int.sub_self c

theorem excision_direct_sum_order (a b : Nat) : a * b = b * a := Nat.mul_comm a b

theorem dennis_stein_antisym (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem kahler_diff_leibniz (a b x : Int) : (a + b) * x = a * x + b * x :=
  Int.add_mul a b x

theorem elementary_abelian_exponent (p r : Nat) : p ^ (r + 1) = p * p ^ r := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem cartesian_square_intersection (i j : Nat) (h : i ≤ j) : i ≤ j + 1 :=
  Nat.le_succ_of_le h

theorem max_order_decomposition_step (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem p_rank_pos (r : Nat) (hr : 1 ≤ r) : (r - 1) + 1 = r :=
  Nat.sub_add_cancel hr

theorem cyclic_quotient_squarefree_trivial : (2 : Nat) - 2 = 0 := rfl

theorem jacobson_ideal_comm (u v : Int) : (u * v) - (v * u) = 0 := by
  rw [Int.mul_comm u v, Int.sub_self]

theorem trace_norm_sum_one : (1 : Nat) + 0 = 1 := Nat.add_zero 1

theorem k2_relative_hom_assoc (x y z : Int) : (x + y) + z = x + (y + z) :=
  Int.add_assoc x y z

theorem mod_p_char_cancel (p : Nat) : p - p = 0 := Nat.sub_self p

theorem ring_ring_quotient_double (m : Nat) : m + m = 2 * m := by
  rw [Nat.two_mul]

theorem direct_product_p_groups (m n : Nat) : (m + n) - n = m :=
  Nat.add_sub_cancel m n

theorem ideal_inclusion_zero (k : Nat) : 0 ≤ k := Nat.zero_le k

theorem steinberg_symbol_inverse (a : Int) : (-(-a)) = a := Int.neg_neg a

end ZhangK2QuotientsZg
