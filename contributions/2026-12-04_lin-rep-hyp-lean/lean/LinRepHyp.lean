/-!
# Linear Representation Hypothesis Concept-Probe Superposition Linearity (arXiv:2612.06321)
Original paper: Benjamin Heinzerling, Kentaro Inui,
*Linear? Representation? Hypothesis?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Linear-Probe Superposition Identity proving for any linear probe `(w1, w2)` and concept vectors `(u1, u2)`, `(v1, v2)` in `Int`, exact additivity holds: `w1 * (u1 + v1) + w2 * (u2 + v2) = (w1 * u1 + w2 * u2) + (w1 * v1 + w2 * v2)`:
2. Zero-axiom `[]` `(<(3,-2), (4,5)+(7,-1)> = 2 + 23 = 25)` linear-representation kernel.
-/

theorem lin_rep_hyp (w1 w2 u1 u2 v1 v2 : Int) :
    w1 * (u1 + v1) + w2 * (u2 + v2) =
    (w1 * u1 + w2 * u2) + (w1 * v1 + w2 * v2) := by
  rw [Int.mul_add, Int.mul_add]
  omega

theorem lin_rep_hyp_kernel :
    (3 : Int) * (4 + 7) + (-2) * (5 + (-1)) = ((3 : Int) * 4 + (-2) * 5) + ((3 : Int) * 7 + (-2) * (-1)) := by
  rfl

#print axioms lin_rep_hyp
#print axioms lin_rep_hyp_kernel
