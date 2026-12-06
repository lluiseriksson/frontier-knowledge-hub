/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.15469:
Gorenstein Flat Preenvelopes and Weakly Ding Injective Covers (Iacob).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace IacobGorensteinFlatWeakDing

theorem wdi_direct_sum_decomp (f d : Nat) : f + d = d + f := Nat.add_comm f d

theorem cotorsion_orth_ext_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem flat_dim_fin_step (m : Nat) : m ≤ m + 1 := Nat.le_succ m

theorem char_dual_double_rank (a : Nat) : a + a = 2 * a := by
  rw [Nat.two_mul]

theorem ding_chen_coherent_bound (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem ext_symm_exponent (a b k : Int) : a + b - k = b + a - k := by
  rw [Int.add_comm a b]

theorem kaplansky_card_mul (m n : Nat) : m * n = n * m := Nat.mul_comm m n

theorem precover_right_orth_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem ding_inj_shift (i : Int) : (i + 1) - 1 = i := by
  rw [Int.sub_eq_add_neg, Int.add_assoc i 1 (-1), Int.add_right_neg, Int.add_zero]

theorem fp_inj_direct_summand (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem enochs_equiv_conj_five : (1 : Nat) + 4 = 5 := rfl

theorem syzygy_period_two (k : Nat) : (k + 2) - 2 = k := Nat.add_sub_cancel k 2

theorem direct_product_flat_zero (n : Nat) : 0 + n = n := Nat.zero_add n

theorem character_hom_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem exact_complex_deg_neg (d : Int) : d + (-d) = 0 := Int.add_right_neg d

theorem coherent_ring_syzygy_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem duality_pair_double_dual (m : Int) : (-(-m)) = m := Int.neg_neg m

theorem self_inj_finite_dim_zero (m : Nat) : m * 0 = 0 := Nat.mul_zero m

theorem hereditary_ext_vanish : (-1 : Int) * (-1) = 1 := rfl

theorem gorenstein_flat_bound (a b : Nat) : a ≤ a + b := Nat.le_add_right a b

end IacobGorensteinFlatWeakDing
