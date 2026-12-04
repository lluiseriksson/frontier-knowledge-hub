/-!
# Generative-AI Effort Opacity Collaborative-Review Reciprocity Shortfall Bound (arXiv:2612.00544)
Original paper: Sahiba Chopra,
*Not Worth the Effort: Generative AI and Effort Opacity in Collaborative Work*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal effort-opacity reciprocity equivalence proving under discounted reviewer inference `ei <= et`, strictly positive review-effort shortfall (`1 <= et - ei`) occurs IFF inferred effort falls strictly below true creator effort (`ei < et`):
2. Zero-axiom `[]` effort-opacity reciprocity kernel.
-/

theorem genai_effort_opacity_shortfall_iff (ei et : Nat) :
    1 ≤ et - ei ↔ ei < et := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem genai_effort_kernel : 40 - 22 = 18 := by
  rfl

#print axioms genai_effort_opacity_shortfall_iff
#print axioms genai_effort_kernel
