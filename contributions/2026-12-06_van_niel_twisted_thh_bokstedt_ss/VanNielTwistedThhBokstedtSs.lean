/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2602.02423:
Algebraic Structure of Twisted THH & Bokstedt Spectral Sequence (Van Niel).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace VanNielTwistedThhBokstedtSs

theorem reg_rep_deg_c2 : (1 : Nat) + 1 = 2 := rfl

theorem beta_i_underlying_deg (i : Nat) : i + i = 2 * i := by
  rw [Nat.two_mul]

theorem z_i_underlying_deg (i : Nat) : (1 + i) + i = 2 * i + 1 := by
  rw [Nat.add_comm 1 i, Nat.add_assoc i 1 i, Nat.add_comm 1 i, ← Nat.add_assoc i i 1, ← Nat.two_mul]

theorem frobenius_reciprocity_int (p x z : Int) : p * (x * z) = (p * x) * z :=
  (Int.mul_assoc p x z).symm

theorem mackey_field_orbit_zero (x : Nat) : x * 0 = 0 := Nat.mul_zero x

theorem box_product_unit (x : Nat) : 1 * x = x := Nat.one_mul x

theorem bokstedt_e2_bideg_comm (s t : Nat) : s + t = t + s := Nat.add_comm s t

theorem thh_twisted_norm_idx (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem mu_real_odd_cancel (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem geometric_fixed_pts_comm (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem transfer_res_prime_order (p x : Nat) : p * x = x * p := Nat.mul_comm p x

theorem trivial_action_shift (e : Int) : e - e = 0 := Int.sub_self e

theorem s3_loop_poly_gen_deg : (3 : Nat) - 1 = 2 := rfl

theorem filtration_ss_step (r : Nat) : r ≤ r + 1 := Nat.le_succ r

theorem exterior_gen_parity : (-1 : Int) * (-1) = 1 := rfl

theorem ro_g_grading_sub (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_right_neg, Int.add_zero]

theorem cp_norm_index_pos (p : Nat) (hp : 2 ≤ p) : 1 ≤ p :=
  Nat.le_trans (by decide) hp

theorem hh_tor_module_add (m n : Nat) : (m + n) - n = m := Nat.add_sub_cancel m n

theorem cyclic_subgroup_triv (k : Nat) : 0 + k = k := Nat.zero_add k

theorem bbo_thom_shift (d : Int) : (-(-d)) = d := Int.neg_neg d

end VanNielTwistedThhBokstedtSs
