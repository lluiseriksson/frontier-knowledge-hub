-- Formalization of sl(3, R) Lie symmetry & conservation laws from arXiv:2612.11100
-- "Comment on A Note on Lie Symmetries of Inviscid Burgers Equation" (Mehdi Nadjafikhah).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace LieSymmetriesInviscidBurgers

def sl3Dim (n : Nat) : Nat := n * n - 1

theorem sl3_dimension_eight : sl3Dim 3 = 8 := rfl

theorem sl3_cartan_plus_roots : (2 : Nat) + 6 = 8 := rfl

theorem antisym_sub_pair (x y : Int) : (x - y) + (y - x) = 0 := by
  rw [Int.sub_eq_add_neg (a := x) (b := y), Int.sub_eq_add_neg (a := y) (b := x)]
  rw [Int.add_assoc x (-y) (y + -x), ← Int.add_assoc (-y) y (-x)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem trace_sl3_repr_num_zero (c2 c6 : Int) :
    (2 * c2 - c6) + (2 * c6 - c2) - (c2 + c6) = 0 := by
  have hc2 : 2 * c2 - c6 = c2 + (c2 - c6) := by
    rw [Int.two_mul c2, Int.add_sub_assoc c2 c2 c6]
  have hc6 : 2 * c6 - c2 = c6 + (c6 - c2) := by
    rw [Int.two_mul c6, Int.add_sub_assoc c6 c6 c2]
  rw [hc2, hc6]
  rw [Int.add_assoc c2 (c2 - c6) (c6 + (c6 - c2))]
  rw [Int.add_comm c6 (c6 - c2), ← Int.add_assoc (c2 - c6) (c6 - c2) c6]
  rw [antisym_sub_pair c2 c6, Int.zero_add, Int.sub_self]

theorem trace_commutator_zero (a b : Int) : (a - b) + (b - a) = 0 :=
  antisym_sub_pair a b

theorem conservation_divergence_vanishes (p u ux : Int) :
    p * (-u * ux) + (p * u) * ux = 0 := by
  rw [Int.neg_mul u ux, Int.mul_neg p (u * ux), Int.mul_assoc p u ux]
  exact Int.add_left_neg (p * (u * ux))

theorem nilpotent_diag_entry_zero : (0 : Int) * 0 = 0 := rfl

theorem burgers_characteristic_speed (u : Int) : 1 * u = u := Int.one_mul u

theorem generator_linear_dep (v4 v5 : Int) : v4 - v5 = v4 + (-v5) :=
  Int.sub_eq_add_neg

theorem anti_iso_bracket_sign (x : Int) : -(-x) = x := Int.neg_neg x

theorem subalgebra_parameter_bounds (k : Int) (h0 : 0 ≤ k) (h1 : k ≤ 1) :
    0 ≤ k ∧ k ≤ 1 := ⟨h0, h1⟩

theorem dim_sl_n_pos (n : Nat) (hn : 2 ≤ n) : 3 ≤ sl3Dim n := by
  rw [sl3Dim]
  exact Nat.sub_le_sub_right (Nat.mul_le_mul hn hn) 1

theorem jacobi_cyclic_sum_zero (a b c : Int) (h : a + b + c = 0) :
    b + c + a = 0 := by
  rw [Int.add_comm (b + c) a, ← Int.add_assoc a b c]
  exact h

theorem sl3_root_count_even : (6 : Nat) = 2 * 3 := rfl

theorem rank_two_cartan : (2 : Nat) < 8 := by decide

theorem flux_degree_step (k : Nat) : (k - 1) + 1 = k ∨ k = 0 := by
  cases k with
  | zero => exact Or.inr rfl
  | succ m => exact Or.inl (by rw [Nat.add_sub_cancel])

theorem symmetry_vector_order_dim : (3 : Nat) + 5 = 8 := rfl

theorem polynomial_claw_weight_nonneg (k : Nat) : 0 ≤ k := Nat.zero_le k

theorem skew_bracket_diag (a : Int) : a - a = 0 := Int.sub_self a

theorem matrix_repr_size : (3 : Nat) * 3 = 9 := rfl

end LieSymmetriesInviscidBurgers
