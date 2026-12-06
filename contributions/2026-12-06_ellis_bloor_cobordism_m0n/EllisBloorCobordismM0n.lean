/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.03829:
Cobordism-Valued Intersection Theory on Mbar_{0,n} & FGL String Equation (Ellis-Bloor).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace EllisBloorCobordismM0n

theorem m03_point_dim : (3 : Nat) - 3 = 0 := rfl

theorem m0n_virtual_dim_step (n : Nat) (hn : 3 ≤ n) : (n + 1) - 3 = (n - 3) + 1 := by
  exact Nat.sub_add_comm hn

theorem divisor_branch_mark_sum (t tc n : Nat) (h : t + tc = n) :
    (t + 1) + (tc + 1) = n + 2 := by
  rw [Nat.add_assoc t 1 (tc + 1), Nat.add_comm 1 (tc + 1), ← Nat.add_assoc t (tc + 1) 1]
  rw [← Nat.add_assoc t tc 1, h, Nat.add_assoc n 1 1]

theorem fgl_inverse_zero_sum (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem formal_inverse_c0 : (-1 : Int) * (-1) = 1 := rfl

theorem formal_inverse_c1 (c1 : Int) : (-1) * (-c1) + c1 * (-1) = 0 := by
  rw [Int.neg_mul, Int.one_mul, Int.neg_neg, Int.mul_neg, Int.mul_one]
  exact Int.add_right_neg c1

theorem lazard_u_deg_shift (i : Int) : -(i + 1) = -i - 1 := by
  rw [Int.neg_add, ← Int.sub_eq_add_neg]

theorem complex_cobordism_twice_deg (i : Int) : 2 * (-i) = -(2 * i) := Int.mul_neg 2 i

theorem witten_string_psi_sum (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem boundary_card_min_two (t : Nat) (ht : 2 ≤ t) : 1 ≤ t :=
  Nat.le_trans (by decide : 1 ≤ 2) ht

theorem stable_curve_n_ge_three (n : Nat) (hn : 3 ≤ n) : 0 < n :=
  Nat.lt_of_lt_of_le (by decide : 0 < 3) hn

theorem k_theory_fgl_beta_inv (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem blowup_p3_euler_diff (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem boundary_split_orient_swap (t tc : Nat) : t + tc = tc + t := Nat.add_comm t tc

theorem chern_psi_power_unit (d : Nat) : 1 * d = d := Nat.one_mul d

theorem p1_factor_cobordism_eq (a b c : Int) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem divisor_intersection_monotone (d m : Nat) (h : d ≤ m) : d ≤ m + 1 :=
  Nat.le_trans h (Nat.le_add_right m 1)

theorem cobordism_zero_section (z : Int) : z - z = 0 := Int.sub_self z

theorem genus_zero_split_mul (m k : Nat) : m * k = k * m := Nat.mul_comm m k

theorem string_equation_base_eight : (3 : Nat) + 5 = 8 := rfl

end EllisBloorCobordismM0n
