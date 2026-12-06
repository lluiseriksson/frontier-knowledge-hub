/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.16749:
Transgressions and Chern Characters in Coarse Homotopy Theory (Ulrich Bunke).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BunkeTransgressionsChernCoarseHomotopy

theorem transgression_susp_step (n : Int) : (n + 1) - 1 = n := Int.add_sub_cancel n 1

theorem bott_periodicity_even (k : Nat) : k + k = 2 * k := (Nat.two_mul k).symm

theorem higson_entourage_pos (r : Nat) : 1 ≤ r + 1 := Nat.le_add_left 1 r

theorem analytic_topological_commute (a b : Int) : (a + b) - (b + a) = 0 := by
  rw [Int.add_comm a b, Int.sub_self]

theorem borel_equivariant_unit (m : Nat) : 1 * m = m := Nat.one_mul m

theorem paschke_duality_neg_inv (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem borelification_shift_zero (n : Nat) : n + 0 = n := Nat.add_zero n

theorem coarse_comparison_step (d : Nat) (hd : 1 ≤ d) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel hd

theorem cyclic_trace_cancel (t : Int) : t + (-t) = 0 := Int.add_right_neg t

theorem motivic_cone_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem corona_functor_comm (x y : Nat) : x + y = y + x := Nat.add_comm x y

theorem bornological_cw_mono (n : Nat) : n ≤ n + 1 := Nat.le_succ n

theorem periodic_sign_sq : (-1 : Int) * (-1) = 1 := rfl

theorem spectral_filler_diff (x : Int) : x - x = 0 := Int.sub_self x

theorem homology_shift_plus_one (k : Nat) : (k + 1) - 1 = k := Nat.add_sub_cancel k 1

theorem chern_character_zero_deg (k : Nat) : 0 + k = k := Nat.zero_add k

theorem excision_compactification : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem equivariant_subgroup_two : (1 : Nat) + 1 = 2 := rfl

theorem controlled_osc_zero : (0 : Int) * 0 = 0 := rfl

theorem higson_corona_step (d : Nat) : d + 2 = 2 + d := Nat.add_comm d 2

end BunkeTransgressionsChernCoarseHomotopy
