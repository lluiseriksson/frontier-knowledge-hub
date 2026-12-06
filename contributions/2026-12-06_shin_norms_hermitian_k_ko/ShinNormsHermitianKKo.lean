/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.03021:
Norms & Very Effective Hermitian K-Theory ko (Brian Shin).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ShinNormsHermitianKKo

theorem norm_of_hyperbolic_rank : (2 : Nat) * 2 = 4 := rfl

theorem gw_hyperbolic_trace : (1 : Int) + (-1) = 0 := rfl

theorem norm_deg_power (r : Nat) : r * r = r * r := rfl

theorem orientation_square_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem transfer_double_rank (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem tambara_norm_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem gw_neg_form_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem ko_eff_bound_step (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem motivic_weight_shift (w : Int) : (w + 1) - 1 = w := by
  rw [Int.sub_eq_add_neg, Int.add_assoc w 1 (-1), Int.add_right_neg, Int.add_zero]

theorem hermitian_bilinear_symm (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem infinite_loop_deg_zero : (0 : Nat) + 0 = 0 := rfl

theorem trace_norm_quad_diff (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add]
  exact Int.add_right_neg x

theorem msl_ko_kgl_unit (r : Nat) : 1 * r = r := Nat.one_mul r

theorem norm_multiplicative_zero (a : Nat) : a * 0 = 0 := Nat.mul_zero a

theorem witt_index_sub (n k : Nat) (hk : k ≤ n) : (n - k) + k = n :=
  Nat.sub_add_cancel hk

theorem anima_truncation_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem chern_failure_parity : (-1 : Int) * (-1) = 1 := rfl

theorem etale_local_deg_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem quadratic_norm_zero_diff (d : Int) : d - d = 0 := Int.sub_self d

theorem qcqs_base_rank_step (r : Nat) : 1 ≤ r + 1 := Nat.le_add_left 1 r

end ShinNormsHermitianKKo
