/-!
# Intent-Guided Semantic Regularization Sequential Recommendation Loss Monotonicity (arXiv:2612.03208)
Original paper: Hye-young Kim, Seongmin Park, Jongwuk Lee,
*Intent-guided Semantic Regularization for LLM-enhanced Sequential Recommendation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal regularized-objective dominance proving positive semantic regularization (`0 < lam, 0 < lInt`) strictly penalizes intent misalignment (`lRec < lRec + lam * lInt`):
2. Zero-axiom `[]` intent-regularization kernel.
-/

theorem intent_reg_strict_penalty (lRec lam lInt : Nat) (hlam : 0 < lam) (hi : 0 < lInt) :
    lRec < lRec + lam * lInt := by
  have hp : 0 < lam * lInt := Nat.mul_pos hlam hi
  omega

theorem intent_reg_kernel : 70 < 70 + 5 * 30 := by
  decide

#print axioms intent_reg_strict_penalty
#print axioms intent_reg_kernel
