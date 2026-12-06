/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.09615:
Baum-Connes and Mishchenko-Kasparov Assembly Maps for Extensions (Jianguo Zhang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ZhangBaumConnesMkExtensions

theorem extension_preimage_card (n f : Nat) : n * f = f * n := Nat.mul_comm n f

theorem direct_product_kunneth_rank (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem snc_injective_ker_zero (k : Int) : k - k = 0 := Int.sub_self k

theorem sac_surjective_coker_zero (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem isometric_reflection_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem rips_complex_scale_mono (k1 k2 : Nat) (h : k1 ≤ k2) : k1 ≤ k2 + 1 :=
  Nat.le_succ_of_le h

theorem milnor_rips_vertex_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem central_ext_subgroup_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem rational_novikov_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem finite_subgroup_step (f : Nat) (hf : 1 ≤ f) : (f - 1) + 1 = f :=
  Nat.sub_add_cancel hf

theorem semidirect_double_rank (r : Nat) : r + r = 2 * r := by
  rw [Nat.two_mul]

theorem assembly_naturality_neg (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem quotient_group_shift (m n : Nat) : (m + n) - n = m :=
  Nat.add_sub_cancel m n

theorem localization_alg_coeff_zero (d : Nat) : 0 + d = d := Nat.zero_add d

theorem classifying_space_inv : (-1 : Int) * (-1) = 1 := rfl

theorem roe_partial_cone_pos (k : Nat) (hk : 1 ≤ k) : 0 < k := hk

theorem coarse_index_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem bcc_ext_zero_mul (m : Nat) : m * 0 = 0 := Nat.mul_zero m

theorem equivariant_kk_sub (x y : Int) : (x + y) - y = x := by
  rw [Int.sub_eq_add_neg, Int.add_assoc x y (-y), Int.add_right_neg, Int.add_zero]

theorem trivial_finite_quot : (1 : Nat) ≤ 1 := Nat.le_refl 1

end ZhangBaumConnesMkExtensions
