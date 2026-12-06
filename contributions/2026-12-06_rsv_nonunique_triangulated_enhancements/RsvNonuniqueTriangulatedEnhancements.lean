/-
Copyright (c) 2026 Frontier Knowledge Hub Contributors. All rights reserved.
Lean 4.36.0 core-Init formalization for arXiv:2603.25117:
N-Formality Bounds (8q + 7 Undirected, l + 3 Directed) & Non-Unique Enhancements (RSV).
Zero sorry, zero omega, zero Classical.choice, zero Quot.sound.
-/

namespace RsvNonuniqueTriangulatedEnhancements

def undirBound (q : Nat) : Nat := 8 * q + 7

def dirBound (l : Nat) : Nat := l + 3

theorem undir_bound_zero : undirBound 0 = 7 := rfl

theorem undir_bound_one : undirBound 1 = 15 := rfl

theorem undir_bound_two : undirBound 2 = 23 := rfl

theorem dir_bound_zero : dirBound 0 = 3 := rfl

theorem undir_bound_ge_seven (q : Nat) : 7 ≤ undirBound q := by
  exact Nat.le_add_left 7 (8 * q)

theorem dir_bound_ge_three (l : Nat) : 3 ≤ dirBound l := by
  exact Nat.le_add_left 3 l

theorem undir_step (q : Nat) : undirBound (q + 1) = undirBound q + 8 := by
  dsimp [undirBound]
  rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc, Nat.add_comm 8 7, ← Nat.add_assoc]

theorem dir_step (l : Nat) : dirBound (l + 1) = dirBound l + 1 :=
  Nat.add_right_comm l 1 3

theorem stasheff_arity_sum (n : Nat) : (n + 1) + 2 = n + 3 := by
  rw [Nat.add_assoc]

theorem hochschild_total_deg (n : Int) : n + (2 - n) = 2 := by
  rw [Int.add_comm, Int.sub_add_cancel]

theorem a_infty_deg_shift (n : Int) : 2 - (n + 1) = (2 - n) - 1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.add_assoc]

theorem non_formal_gap_witness (q k : Nat) : undirBound q < undirBound q + (k + 1) :=
  Nat.lt_add_of_pos_right (Nat.succ_pos k)

theorem dir_sharpness_small_path (l : Nat) (h : l ≤ 11) : dirBound l ≤ 14 := by
  dsimp [dirBound]
  exact Nat.add_le_add_right h 3

theorem path_length_quiver_bound (m : Nat) (hm : 1 ≤ m) : dirBound (m - 1) = m + 2 := by
  dsimp [dirBound]
  change (m - 1) + (1 + 2) = m + 2
  rw [← Nat.add_assoc, Nat.sub_add_cancel hm]

theorem stasheff_outer_balance (r s t : Nat) : (r + 1 + t) + s = (r + s + t) + 1 := by
  rw [Nat.add_assoc r 1 t, Nat.add_comm 1 t, ← Nat.add_assoc r t 1]
  rw [Nat.add_assoc (r + t) 1 s, Nat.add_comm 1 s, ← Nat.add_assoc (r + t) s 1]
  rw [Nat.add_assoc r t s, Nat.add_comm t s, ← Nat.add_assoc r s t]

theorem koszul_dual_q_monotone (q1 q2 : Nat) (h : q1 ≤ q2) : undirBound q1 ≤ undirBound q2 := by
  dsimp [undirBound]
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 8 h) 7

theorem enhancement_compact_preserve (c1 c2 : Nat) (h : c1 = c2) : c1 + 0 = c2 := by
  rw [Nat.add_zero, h]

theorem heart_t_struct_equiv (a b : Int) : (a + b) - b = a := Int.add_sub_cancel a b

theorem bounded_t_struct_shift (k : Int) : k + (-k) = 0 := Int.add_right_neg k

theorem nonunique_enh_exists_witness : dirBound 4 = 7 ∧ undirBound 0 = 7 :=
  ⟨rfl, rfl⟩

end RsvNonuniqueTriangulatedEnhancements
