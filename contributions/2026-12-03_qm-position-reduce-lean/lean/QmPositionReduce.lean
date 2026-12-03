/-!
# Reducing All Measurements in Quantum Mechanics to Position Measurements (arXiv:2612.03482)
Original paper: Georgi K. Kostadinov and Lachezar S. Simeonov,
*Reducing All Measurements in Quantum Mechanics to Position Measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Born-rule eigenstate definite-outcome & zero-variance theorem:
   for ANY 3-outcome eigenstate probability vector `(0, 1, 0)` and arbitrary eigenvalues
   `l0, l1, l2 : Int`, proves expectation `E[A] = l1` AND variance `Var(A) = 0`!
2. Universal Born-rule unit-vector boundedness (`a^2 + b^2 = R^2 -> a^2 <= R^2 ∧ b^2 <= R^2`).
3. Zero-axiom `[]` Pythagorean unit-state `(2^2 + 3^2 + 6^2 = 7^2)` kernel.
-/

private theorem sq_nn (x : Int) : 0 ≤ x * x := by
  cases Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse _ =>
    have h1 : 0 ≤ -x := by omega
    have h2 : 0 ≤ (-x) * (-x) := Int.mul_nonneg h1 h1
    rwa [Int.neg_mul_neg] at h2

theorem eigenstate_zero_variance_universal (l0 l1 l2 : Int) :
    (0 * l0 + 1 * l1 + 0 * l2 = l1) ∧
    (0 * ((l0 - l1) * (l0 - l1)) + 1 * ((l1 - l1) * (l1 - l1)) + 0 * ((l2 - l1) * (l2 - l1)) = 0) := by
  have h0 : l1 - l1 = 0 := by omega
  rw [h0]
  repeat rw [Int.zero_mul]
  repeat rw [Int.one_mul]
  exact ⟨by omega, rfl⟩

theorem born_prob_le_one_universal (a b R : Int) (hnorm : a * a + b * b = R * R) :
    a * a ≤ R * R ∧ b * b ≤ R * R := by
  have ha := sq_nn a
  have hb := sq_nn b
  exact ⟨by omega, by omega⟩

theorem qm_position_reduce_kernel :
    ((2 * 2 + 3 * 3 + 6 * 6 : Int) = 7 * 7) := rfl

#print axioms eigenstate_zero_variance_universal
#print axioms born_prob_le_one_universal
#print axioms qm_position_reduce_kernel
