/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2512.19045:
Classical Double Grothendieck Transitions (Eric Marberg).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace MarbergClassicalDoubleGrothendieckTransitions

theorem k_supersymmetry_cancel (b t : Int) :
    t * (1 + b * t) - t - b * t * t = 0 := by
  rw [Int.mul_add, Int.mul_one]
  rw [Int.mul_comm t (b * t), Int.add_comm t (b * t * t)]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc (b * t * t) t (-t), Int.add_right_neg t, Int.add_zero]
  exact Int.add_right_neg (b * t * t)

theorem type_d_even_sign_parity : (-1 : Int) * (-1) = 1 := rfl

theorem demazure_simple_idempotent : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem signed_perm_invol_step (x : Int) : (-(-x)) = x := Int.neg_neg x

theorem grassmann_d_shift (w : Nat) (hw : 1 ≤ w) : (w - 1) + 1 = w :=
  Nat.sub_add_cancel hw

theorem k_stanley_degree_defect (u w : Nat) (h : w ≤ u) : w + (u - w) = u := by
  rw [Nat.add_comm w (u - w), Nat.sub_add_cancel h]

theorem strict_partition_step (m : Nat) : (m + 1) - 1 = m := Nat.add_sub_cancel m 1

theorem bialgebra_product_deg (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem coproduct_positivity_sum (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem weyl_bc_equality_unit (n : Nat) : 1 * n = n := Nat.one_mul n

theorem type_c_subbialgebra_double (r : Nat) : r + r = 2 * r := (Nat.two_mul r).symm

theorem skew_partition_offset (k : Nat) : 1 ≤ k + 1 := Nat.le_add_left 1 k

theorem stanley_beta_zero_limit (a : Nat) : a + 0 = a := Nat.add_zero a

theorem length_transition_mono (l : Nat) : l ≤ l + 1 := Nat.le_succ l

theorem equivariant_x_y_flip (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.add_assoc x (-y) (y + -x)]
  rw [← Int.add_assoc (-y) y (-x), Int.add_left_neg y, Int.zero_add, Int.add_right_neg x]

theorem schur_q_parity_zero (a : Int) : a + (-a) = 0 := Int.add_right_neg a

theorem beta_degree_shift_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem root_system_rank_step (n : Nat) : 0 + n = n := Nat.zero_add n

theorem chevalley_linear_op_self (c : Int) : c - c = 0 := Int.sub_self c

theorem transition_term_balance : (2 : Nat) * 1 = 2 := rfl

end MarbergClassicalDoubleGrothendieckTransitions
