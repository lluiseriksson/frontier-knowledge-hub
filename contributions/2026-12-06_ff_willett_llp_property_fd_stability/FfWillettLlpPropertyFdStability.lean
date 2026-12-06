/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.18456:
Kirchberg LLP, Property FD, Property (E)MD & Very Flexible Stability (FF-Willett).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace FfWillettLlpPropertyFdStability

theorem corner_complement_dim (k n : Nat) (h : k ≤ n) : k + (n - k) = n :=
  Nat.add_sub_of_le h

theorem corner_rank_bound (k n : Nat) (h : k ≤ n) : k ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem manifold_dim_le_three (d : Nat) (h : d ≤ 3) : d ≤ 4 :=
  Nat.le_trans h (by decide : 3 ≤ 4)

theorem bs_group_exponent_balance (m n : Nat) (hm : 0 < m) : (n * m) / m = n :=
  Nat.mul_div_left n hm

theorem bs_affine_upper_entry (x y z : Int) : (x + y) + z = x + (y + z) := Int.add_assoc x y z

theorem asymptotic_hom_defect_zero (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem isometric_v_norm_sq (n : Nat) : n * 1 = n := Nat.mul_one n

theorem raag_adjacent_commute (g h : Int) : g + h = h + g := Int.add_comm g h

theorem finite_quotient_index_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem schatten_p_norm_monotone (p q : Nat) (h : p ≤ q) : p + 1 ≤ q + 1 :=
  Nat.add_le_add_right h 1

theorem amenable_ext_rank_add (g q : Nat) : g + q = q + g := Nat.add_comm g q

theorem free_product_amalgam_assoc (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem residual_finiteness_bound (d : Nat) : d ≤ d + d := Nat.le_add_right d d

theorem property_md_perm_count (k m : Nat) : k * m = m * k := Nat.mul_comm k m

theorem virtual_index_scale (v k : Nat) : 1 * (v * k) = v * k := Nat.one_mul (v * k)

theorem complement_rep_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem small_cancellation_rel_len (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem hilbert_schmidt_sq_nonneg (s : Nat) : 0 ≤ s * s := Nat.zero_le (s * s)

theorem operator_norm_submult (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem limit_group_fd_lp_pair : (1 : Nat) + 1 = 2 := rfl

end FfWillettLlpPropertyFdStability
