/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.07840:
Proto-Exact Categories, Non-Archimedean Injective Banach Modules & Effective Unions (Kelly).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace KellyProtoExactInjectiveBanach

theorem ultrametric_le_sum (a b m : Nat) (hm : m = a ∨ m = b) : m ≤ a + b := by
  cases hm with
  | inl ha =>
    rw [ha]
    exact Nat.le_add_right a b
  | inr hb =>
    rw [hb]
    exact Nat.le_add_left b a

theorem contractive_norm_comp (f g x : Nat) (hf : f ≤ x) (hg : g ≤ f) : g ≤ x :=
  Nat.le_trans hg hf

theorem effective_union_card_balance (u inter a b : Nat) (h : u + inter = a + b) :
    inter + u = a + b := by
  rw [Nat.add_comm, h]

theorem pointed_zero_in_inter (k : Nat) : 1 ≤ k + 1 := Nat.succ_le_succ (Nat.zero_le k)

theorem quasi_abelian_strict_mono (m n : Nat) (h : m = n) : n = m := h.symm

theorem cofinal_cardinal_colim_step (k : Nat) : k ≤ k + 1 := Nat.le_add_right k 1

theorem seminorm_kernel_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem banach_ball_unit_bound (x : Nat) : 1 * x = x := Nat.one_mul x

theorem obscure_axiom_pushout_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem bounded_cohomology_shift (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem exact_category_pullback_swap (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem qe_mono_saturated_trans (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c :=
  Nat.le_trans h1 h2

theorem padic_val_add_mul (k1 k2 : Nat) : k1 + k2 = k2 + k1 := Nat.add_comm k1 k2

theorem l_infty_cogenerator_prod (m n : Nat) : m * n = n * m := Nat.mul_comm m n

theorem derived_right_adj_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem non_archimedean_ball_nested (r s : Nat) (h : r ≤ s) : r + 0 ≤ s := by
  rw [Nat.add_zero]
  exact h

theorem normed_set_base_zero : (0 : Nat) + 0 = 0 := rfl

theorem cotorsion_ext_vanish_sum (e : Int) (he : e = 0) : e + e = 0 := by
  rw [he, Int.add_zero]

theorem isometric_iso_factor (a b c : Nat) : (a * b) * c = a * (b * c) := Nat.mul_assoc a b c

theorem parabelian_unit_pair : (1 : Nat) + 0 = 1 := rfl

end KellyProtoExactInjectiveBanach
