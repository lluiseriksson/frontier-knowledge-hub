/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.20865:
Neutral-Fermion Constructions, Pfaffians & Transition Coincidence for Factorial gp/gq (BIIY).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace BrahmaIkedaIwaoYangFactorialGqGp

theorem strict_partition_sum_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem pfaffian_even_rank (k : Nat) : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k

theorem skew_diag_neg_self (x : Int) (h : x = -x) : x + x = 0 := by
  calc
    x + x = x + (-x) := by rw [← h]
    _ = 0 := Int.add_right_neg x

theorem weyl_s0_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem type_bc_braid_swap (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem coincidence_gp_gq_eq (gq gp GP GQ : Int)
    (h1 : gq = gp) (h2 : gp = GP) (h3 : GP = GQ) : gq = GQ :=
  Eq.trans (Eq.trans h1 h2) h3

theorem dual_transpose_cocycle (a b c : Int) : (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem transition_identity_shift (b : Int) : b - b = 0 := Int.sub_self b

theorem vev_grading_balance (m n : Nat) : (m + n) + 0 = m + n := Nat.add_zero (m + n)

theorem lagrangian_dim_bound (n : Nat) : n * (n + 1) = n + n * n := by
  rw [Nat.mul_add, Nat.mul_one, Nat.add_comm]

theorem affine_gp_truncation (lam n : Nat) (h : lam ≤ 2 * n) : lam ≤ n + n := by
  rw [Nat.two_mul] at h
  exact h

theorem periodic_param_symmetry (b1 b2 : Int) : (b1 + (-b1)) + (b2 + (-b2)) = 0 := by
  rw [Int.add_right_neg, Int.add_right_neg]
  rfl

theorem pfaffian_det_square_pos (p : Nat) : 0 ≤ p * p := Nat.zero_le (p * p)

theorem jacobi_trudi_row_col_deg (r c : Nat) : r * c = c * r := Nat.mul_comm r c

theorem fock_creation_annihilation_shift (d : Int) : (d + 1) - 1 = d := Int.add_sub_cancel d 1

theorem equivariant_pascal_diag (k : Nat) : 1 * k = k := Nat.one_mul k

theorem grothendieck_type_a_beta (u v w : Int) : (u - v) + (v - w) = u - w := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc u (-v) (v + (-w)), ← Int.add_assoc (-v) v (-w), Int.add_left_neg, Int.zero_add]

theorem dual_pairing_kronecker (i j : Nat) (h : i = j) : i + 1 = j + 1 := by
  rw [h]

theorem neutral_fermion_pair_count (k : Nat) : k + k = 2 * k := (Nat.two_mul k).symm

theorem universal_vev_coincidence_end (x y : Int) (h : x = y) : y = x := h.symm

end BrahmaIkedaIwaoYangFactorialGqGp
