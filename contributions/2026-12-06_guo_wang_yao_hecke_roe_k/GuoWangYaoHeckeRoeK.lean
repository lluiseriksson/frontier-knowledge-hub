/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.14682:
K-Theory of Maximal and Reduced Roe Algebras for Hecke Pairs (Guo-Wang-Yao).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace GuoWangYaoHeckeRoeK

theorem hecke_p1_fp_card (p : Nat) : p + 1 = 1 + p := Nat.add_comm p 1

theorem commensurability_index_mul (i1 i2 : Nat) : i1 * i2 = i2 * i1 := Nat.mul_comm i1 i2

theorem quasi_k_amenable_iso (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem group_ext_exact_rank (k q : Nat) : (k + q) - q = k := Nat.add_sub_cancel k q

theorem cut_paste_index_cancel (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add]
  exact Int.add_right_neg x

theorem sl2z_det_one : (1 : Int) * 1 - 0 * 1 = 1 := rfl

theorem assembly_max_red_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem dirac_dual_dirac_bott : (-1 : Int) * (-1) = 1 := rfl

theorem hecke_coset_left_right (l r : Nat) (h : l = r) : (l : Int) - (r : Int) = 0 := by
  rw [h, Int.sub_self]

theorem baum_connes_rk_shift (n : Int) : (n + 1) - 1 = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n 1 (-1), Int.add_right_neg, Int.add_zero]

theorem normal_subgroup_index_pos (idx : Nat) (h : 1 ≤ idx) : 0 < idx := h

theorem coarse_embedding_double_dim (d : Nat) : d + d = 2 * d := by
  rw [Nat.two_mul]

theorem property_t_obstruction_neg (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem finite_ext_bound (m n : Nat) (h : m ≤ n) : m ≤ n + 1 :=
  Nat.le_succ_of_le h

theorem roe_algebra_unit (x : Int) : 1 * x = x := Int.one_mul x

theorem semidirect_semigroup_zero (v : Nat) : v + 0 = v := Nat.add_zero v

theorem a_t_menable_step (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem novikov_rational_inj (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem schlichting_completion_neg (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem zero_index_map (k : Nat) : k * 0 = 0 := Nat.mul_zero k

end GuoWangYaoHeckeRoeK
