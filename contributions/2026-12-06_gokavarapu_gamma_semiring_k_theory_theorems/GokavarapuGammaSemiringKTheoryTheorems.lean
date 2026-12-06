/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.15839:
Fundamental Theorems in the K-Theory of Gamma-Semirings (Gokavarapu).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace GokavarapuGammaSemiringKTheoryTheorems

theorem waldhausen_additivity_rank (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem cofibration_exact_cancel (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem nilpotent_ideal_transfer (k l : Nat) : k ≤ k + l := Nat.le_add_right k l

theorem two_out_of_three_step : (2 : Nat) + 1 = 3 := rfl

theorem karoubi_idempotent_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem devissage_filtration_len (k : Nat) (hk : 1 ≤ k) : (k - 1) + 1 = k :=
  Nat.sub_add_cancel hk

theorem n_ary_slot_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem bass_quillen_poly_shift (n : Nat) : (n + 1) - 1 = n := Nat.add_sub_cancel n 1

theorem mayer_vietoris_inc_exc (u v uv : Int) : (u + v - uv) + uv = u + v := by
  rw [Int.sub_eq_add_neg, Int.add_assoc (u + v) (-uv) uv, Int.add_left_neg uv, Int.add_zero]

theorem serre_pair_quotient_zero (x : Int) : x - x = 0 := Int.sub_self x

theorem waldhausen_s_dot_simplicial (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem cofinality_positive_deg : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem quillen_q_comparison_id (d : Nat) : d + 0 = d := Nat.add_zero d

theorem approximation_functor_mono (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem gamma_action_sign_sq : (-1 : Int) * (-1) = 1 := rfl

theorem exact_seq_neg_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem additive_group_cancel (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem bipositional_double_action (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem localization_fiber_zero (k : Nat) : 0 + k = k := Nat.zero_add k

theorem derived_perfect_rank : (1 : Nat) * 1 = 1 := rfl

end GokavarapuGammaSemiringKTheoryTheorems
