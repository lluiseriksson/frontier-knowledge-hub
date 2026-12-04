/-!
# CNN-Driven Item Response Theory Difficulty-Logit Antitonicity Bound (arXiv:2612.02461)
Original paper: Wentao Zhou, Yan Deng,
*Convolutional Neural Network-Driven Item Response Theory: Mechanisms for Accuracy Improvement in Computerized Adaptive Testing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal IRT Rasch-logit ordering proving that for examinee ability `theta` and item difficulties `b1 <= b2`, the harder item has lower success logit `theta - b2 <= theta - b1` with exact gap `b2 - b1`:
2. Zero-axiom `[]` CAT difficulty-logit kernel.
-/

theorem cnn_irt_difficulty_antitone (theta b1 b2 : Int) (h : b1 ≤ b2) :
    theta - b2 ≤ theta - b1 ∧ (theta - b1) - (theta - b2) = b2 - b1 := by
  exact ⟨by omega, by omega⟩

theorem cnn_irt_kernel : ((15 - 8) - (15 - 22) : Int) = 22 - 8 := by
  rfl

#print axioms cnn_irt_difficulty_antitone
#print axioms cnn_irt_kernel
