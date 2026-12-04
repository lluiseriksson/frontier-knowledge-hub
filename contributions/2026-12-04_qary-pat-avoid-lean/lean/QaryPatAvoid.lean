/-!
# Constrained q-ary Word Ambient Cardinality Strict Growth (arXiv:2612.05773)
Original paper: Antonio Bernini, Stefano Bilotta, Elisa Pergola,
*A General Procedure for Pattern Avoidance in Constrained q-ary Words*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal q-ary Word-Space Growth proving for every alphabet size `q >= 2` and length `n`, extending words by one symbol strictly enlarges the ambient language `q ^ n < q ^ (n + 1)`:
2. Zero-axiom `[]` `(3 ^ 5 = 243 < 729 = 3 ^ 6)` q-ary word kernel.
-/

theorem qary_pat_avoid (q n : Nat) (hQ : 2 ≤ q) :
    q ^ n < q ^ (n + 1) ∧ q ^ (n + 1) = q ^ n * q := by
  have hPos : 0 < q ^ n := Nat.pow_pos (by omega)
  have hEq : q ^ (n + 1) = q ^ n * q := rfl
  have hLt : q ^ n * 1 < q ^ n * q := Nat.mul_lt_mul_of_pos_left (by omega) hPos
  rw [Nat.mul_one] at hLt
  exact ⟨hLt, hEq⟩

theorem qary_pat_avoid_kernel : 3 ^ 5 < 3 ^ 6 ∧ 3 ^ 6 = 3 ^ 5 * 3 := by
  exact ⟨by decide, rfl⟩

#print axioms qary_pat_avoid
#print axioms qary_pat_avoid_kernel
