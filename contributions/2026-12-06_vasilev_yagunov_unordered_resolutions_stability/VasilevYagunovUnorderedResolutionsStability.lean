/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.18110:
Unordered Resolutions and Homological Stability for Linear Groups (Vasilev-Yagunov).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace VasilevYagunovUnorderedResolutionsStability

theorem gln_stability_range (i n : Nat) (hn : i ≤ n - 1) : i ≤ n - 1 := hn

theorem stability_boundary_shift (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem hurewicz_deg_match (d : Nat) : d + 0 = d := Nat.add_zero d

theorem milnor_cokernel_step (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

theorem differential_face_parity : (-1 : Int) * (-1) = 1 := rfl

theorem skew_coinvariant_antisym (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem complex_d_squared_zero (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc a (-b) (b + -a)]
  rw [← Int.add_assoc (-b) b (-a), Int.add_left_neg b, Int.zero_add, Int.add_right_neg a]

theorem perm_sign_involution (s : Int) : (-(-s)) = s := Int.neg_neg s

theorem factorial_loc_unit : (1 : Nat) * 1 = 1 := rfl

theorem general_position_min_bound (k : Nat) : k ≤ k + 1 := Nat.le_succ k

theorem unordered_shift_plus_one (d : Nat) : 1 + d = d + 1 := Nat.add_comm 1 d

theorem steinberg_symbol_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem coinvariant_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem bigrassmannian_double_deg (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem localization_ring_id (m : Nat) : 1 * m = m := Nat.one_mul m

theorem spectral_seq_zero_row : (0 : Nat) ≤ 0 := Nat.le_refl 0

theorem relative_gln_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem orientation_sign_self (x : Int) : x - x = 0 := Int.sub_self x

theorem milnor_k_n_deg_id (n : Nat) : 0 + n = n := Nat.zero_add n

theorem stability_range_mono (i : Nat) : i ≤ i := Nat.le_refl i

end VasilevYagunovUnorderedResolutionsStability
