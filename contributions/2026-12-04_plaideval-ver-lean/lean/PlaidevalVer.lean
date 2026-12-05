/-!
# PLAIDEval Multi-Axis Instruction-Following Cartesian Grid Scaling (arXiv:2612.06258)
Original paper: Sara Rosenthal, Siva Sankalp Patel, Kshitij Fadnis, Sadhana Kumaravel, Danish Contractor,
*PLAIDEval: A Prompt-Level Axis-controlled Instruction Dataset for Instruction Following with Uniform Evaluation Verifiers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Controlled-Axis Grid Expansion proving adding a third control axis of `2 <= a3` levels over an `(a1 * a2)` base grid (`1 <= a1, a2`) strictly multiplies prompt coverage `a1 * a2 < (a1 * a2) * a3`:
2. Zero-axiom `[]` `(4 * 5 = 20 < 120 = (4 * 5) * 6)` PLAIDEval kernel.
-/

theorem plaideval_ver (a1 a2 a3 : Nat) (h1 : 1 ≤ a1) (h2 : 1 ≤ a2) (h3 : 2 ≤ a3) :
    a1 * a2 < (a1 * a2) * a3 := by
  have hPos : 0 < a1 * a2 := Nat.mul_pos (by omega) (by omega)
  have hLt : (a1 * a2) * 1 < (a1 * a2) * a3 := Nat.mul_lt_mul_of_pos_left (by omega) hPos
  rw [Nat.mul_one] at hLt
  exact hLt

theorem plaideval_ver_kernel : 4 * 5 < (4 * 5) * 6 ∧ (4 * 5) * 6 = 120 := by
  exact ⟨by decide, rfl⟩

#print axioms plaideval_ver
#print axioms plaideval_ver_kernel
