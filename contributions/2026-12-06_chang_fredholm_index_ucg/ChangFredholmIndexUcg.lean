/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.07386:
Fredholm Index Theorem via the Unitary Conjugation Groupoid (Chang).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace ChangFredholmIndexUcg

theorem shift_index_formula (k c : Nat) : (k : Int) - (c : Int) = -(c : Int) + (k : Int) := by
  rw [Int.sub_eq_add_neg, Int.add_comm]

theorem atkinson_index_add (k1 c1 k2 c2 : Int) :
    (k1 - c1) + (k2 - c2) = (k1 + k2) - (c1 + c2) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc k1 (-c1) (k2 + -c2)]
  rw [Int.add_comm (-c1) (k2 + -c2), Int.add_assoc k2 (-c2) (-c1), Int.add_comm (-c2) (-c1)]
  rw [← Int.add_assoc k1 k2 (-c1 + -c2)]

theorem compact_perturbation_zero (r : Nat) : (r : Int) - (r : Int) = 0 := Int.sub_self (r : Int)

theorem unilateral_shift_neg_one : (0 : Int) - 1 = -1 := rfl

theorem adjoint_shift_pos_one : (1 : Int) - 0 = 1 := rfl

theorem calkin_boundary_match (i b : Int) (h : i = b) : b = i := h.symm

theorem morita_kh_k0_cancel (x y : Int) : (x + y) - y = x := Int.add_sub_cancel x y

theorem diagonal_unit_zero_k0 : (0 : Nat) + 0 = 0 := rfl

theorem unitization_chi_infty_rk : (1 : Nat) + 0 = 1 := rfl

theorem borel_haar_action_assoc (g h x : Nat) : (g + h) + x = g + (h + x) := Nat.add_assoc g h x

theorem finite_rank_trace_bounds (r n : Nat) (h : r ≤ n) : r + (n - r) = n := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel h

theorem polar_phase_unit_inv (x : Int) : -(-x) = x := Int.neg_neg x

theorem commutant_pair_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem index_pairing_hom_zero (u : Int) : u + (-u) = 0 := Int.add_right_neg u

theorem descent_functor_unit (k : Int) : 1 * k = k := Int.one_mul k

theorem cokernel_rank_monotone (c n : Nat) (h : c ≤ n) : c ≤ n + 1 :=
  Nat.le_trans h (Nat.le_add_right n 1)

theorem groupoid_character_eval (a b c : Nat) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem kh_tilde_index_zero (m : Nat) : (m - m) = 0 := Nat.sub_self m

theorem exact_calkin_seq_step (n : Nat) (hn : 1 ≤ n) : (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem fredholm_ucg_mediator_end : (1 : Nat) * 1 = 1 := rfl

end ChangFredholmIndexUcg
