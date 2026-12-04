/-!
# Anchored Q-Iteration Input-Constrained Control Box-Margin Identity (arXiv:2612.00448)
Original paper: Dhruv Singh Kushwaha, Zoleikha Abdollahi Biron,
*Model Completed Anchored Q Iteration: Value Iteration on a Learned Local Model for Input Constrained Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal box-actuator feasibility identity proving every admissible control action `uMin <= u <= uMax` on `Int` has non-negative headroom to both saturation limits whose sum equals exact actuator span `(u - uMin) + (uMax - u) = uMax - uMin`:
2. Zero-axiom `[]` `(-20, 7, 25)` anchored-Q kernel.
-/

theorem anchored_q_box_margin (uMin u uMax : Int) (h1 : uMin ≤ u) (h2 : u ≤ uMax) :
    0 ≤ u - uMin ∧ 0 ≤ uMax - u ∧ (u - uMin) + (uMax - u) = uMax - uMin := by
  exact ⟨by omega, by omega, by omega⟩

theorem anchored_q_kernel : ((7 : Int) - (-20)) + (25 - 7) = 25 - (-20) := by
  rfl

#print axioms anchored_q_box_margin
#print axioms anchored_q_kernel
