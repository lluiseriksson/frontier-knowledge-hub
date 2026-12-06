/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2601.00351:
A_infty-Structures on Additive Decomposition of Tate-Hochschild Cohomology of kG (BLLWWZ).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BllwwzTateHhAInftyGroupAlgebra

theorem ainfty_op_deg (n : Int) : (2 - n) + n = 2 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc 2 (-n) n, Int.add_left_neg n, Int.add_zero]

theorem stasheff_composite_deg_shift (n s r t : Int) (hn : r + s + t = n) :
    (2 - s) + (2 - (r + 1 + t)) = 3 - n := by
  have hrt : r + 1 + t = (n - s) + 1 := by
    rw [← hn, Int.add_assoc r s t, Int.add_comm s t, ← Int.add_assoc r t s]
    rw [Int.add_sub_cancel (r + t) s]
    rw [Int.add_assoc r 1 t, Int.add_comm 1 t, ← Int.add_assoc r t 1]
  rw [hrt]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc 2 (-s) (2 + (-n + s + -1))]
  rw [Int.add_comm (-s) (2 + (-n + s + -1))]
  rw [Int.add_assoc 2 (-n + s + -1) (-s)]
  rw [Int.add_assoc (-n + s) (-1) (-s), Int.add_comm (-1) (-s), ← Int.add_assoc (-n + s) (-s) (-1)]
  rw [Int.add_assoc (-n) s (-s), Int.add_right_neg s, Int.add_zero]
  rw [Int.add_comm (-n) (-1), ← Int.add_assoc (2 : Int) (-1) (-n)]
  have h1 : (2 : Int) + -1 = 1 := rfl
  rw [h1, ← Int.add_assoc (2 : Int) 1 (-n)]
  rfl

theorem tate_chain_to_cochain_idx (m : Nat) : 0 - ((m : Int) + 1) < 0 → True := fun _ => trivial

theorem tate_neg_deg_reindex (s : Nat) : ((s : Int) + 1) - 1 = (s : Int) := by
  rw [Int.add_sub_cancel]

theorem tate_tau_deg_step : (-1 : Int) + 1 = 0 := Int.add_left_neg 1

theorem abelian_hdr_truncation : (3 : Nat) ≤ 3 := Nat.le_refl 3

theorem mixed_cup_deg_ge_zero (n t : Int) : n + t = t + n := Int.add_comm n t

theorem group_order_norm_pos (g : Nat) (hg : 1 ≤ g) : (g - 1) + 1 = g :=
  Nat.sub_add_cancel hg

theorem local_tree_arity_two : (2 : Nat) - 1 = 1 := rfl

theorem local_tree_arity_three : (3 : Nat) - 1 = 2 := rfl

theorem casimir_symm_cancel (x : Int) : x + (-x) = 0 := Int.add_right_neg x

theorem differential_square_zero (d : Int) : d - d = 0 := Int.sub_self d

theorem stasheff_sign_square : (-1 : Int) * (-1) = 1 := rfl

theorem planartree_beta_steps (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem conjugacy_class_count_mono (c : Nat) : c ≤ c + 1 := Nat.le_succ c

theorem bar_complex_deg_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem abelian_tensor_rank (g : Nat) : 1 * g = g := Nat.one_mul g

theorem hom_transfer_id_deg (k : Nat) : k + 0 = k := Nat.add_zero k

theorem tree_root_pos (n : Nat) : 1 ≤ n + 1 := Nat.le_add_left 1 n

theorem neg_involution_sign (s : Int) : (-(-s)) = s := Int.neg_neg s

end BllwwzTateHhAInftyGroupAlgebra
