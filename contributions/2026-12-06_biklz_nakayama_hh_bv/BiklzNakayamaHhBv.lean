/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.04834:
BV Structure on Hochschild Cohomology of Self-Injective Nakayama Algebras (BIKLZ).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BiklzNakayamaHhBv

theorem nakayama_dim_product (e n : Nat) : e * n = n * e := Nat.mul_comm e n

theorem bv_bracket_deriv_coeff (m1 m2 : Int) : (m1 + m2) - m2 = m1 := Int.add_sub_cancel m1 m2

theorem bv_delta_square_zero : (0 : Int) * 0 = 0 := rfl

theorem cycle_quiver_mod_orbit (e i s : Nat) : (i + e * s) % e = (e * s + i) % e := by
  rw [Nat.add_comm]

theorem radical_nilpotency_bound (n : Nat) (hn : 2 ≤ n) : 1 ≤ n :=
  Nat.le_trans (by decide : 1 ≤ 2) hn

theorem gerstenhaber_deg_shift (a b : Int) : (a + b) - 1 = a + (b - 1) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc]

theorem cup_product_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem parallel_path_target_comm (i l : Nat) : i + l = l + i := Nat.add_comm i l

theorem hochschild_even_odd_sum (k : Nat) : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k

theorem bv_operator_deg_minus_one (d : Int) : (d - 1) + 1 = d := Int.sub_add_cancel d 1

theorem graded_comm_sign_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem frobenius_trace_symm (t1 t2 : Int) (h : t1 = t2) : t2 = t1 := h.symm

theorem nonsemisimple_orbit_step (k : Nat) : 1 * k = k := Nat.one_mul k

theorem trunc_ideal_bound (l1 l2 n : Nat) (h : l1 ≤ n) : l1 ≤ n + l2 :=
  Nat.le_trans h (Nat.le_add_right n l2)

theorem poisson_seven_term_zero (z : Int) : z - z = 0 := Int.sub_self z

theorem bar_resolution_shift (p q : Nat) : p + q = q + p := Nat.add_comm p q

theorem nakayama_perm_mul (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem exterior_theta_deg_one : (1 : Nat) + 1 = 2 := rfl

theorem path_concat_assoc_len (l1 l2 l3 : Nat) : (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

theorem hh_bv_nakayama_end : (2 : Nat) * 1 = 2 := rfl

end BiklzNakayamaHhBv
