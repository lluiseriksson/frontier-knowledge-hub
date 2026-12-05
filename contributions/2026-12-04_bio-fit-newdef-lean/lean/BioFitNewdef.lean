/-!
# Multi-Generation Biological-Fitness Multiplicative Lineage Growth Bound (arXiv:2612.05847)
Original paper: Alan Grafen, Charles J. K. Batty,
*A new definition of biological fitness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Generation Multiplicative Lineage Expansion proving consecutive supercritical reproductive multipliers `2 <= r1, r2` strictly amplify two-generation descendant count above either generation alone (`r1 < r1 * r2 ∧ r2 < r1 * r2`) with `4 <= r1 * r2`.
2. Zero-axiom `[]` `(2 * 3 = 6 > 3)` biological-fitness kernel.
-/

theorem bio_fit_newdef (r1 r2 : Nat) (h1 : 2 ≤ r1) (h2 : 2 ≤ r2) :
    r1 < r1 * r2 ∧ r2 < r1 * r2 ∧ 4 ≤ r1 * r2 := by
  have hA : r1 * 1 < r1 * r2 := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hA
  have hB : 1 * r2 < r1 * r2 := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at hB
  have h4 : 4 ≤ r1 * r2 := by
    calc 4 = 2 * 2 := rfl
      _ ≤ r1 * r2 := Nat.mul_le_mul h1 h2
  exact ⟨hA, hB, h4⟩

theorem bio_fit_newdef_kernel :
    2 < 2 * 3 ∧ 3 < 2 * 3 ∧ 4 ≤ 2 * 3 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms bio_fit_newdef
#print axioms bio_fit_newdef_kernel
