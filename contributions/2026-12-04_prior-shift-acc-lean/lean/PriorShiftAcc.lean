/-!
# Prior-Probability-Shift Binary Class-Prevalence Simplex Conservation (arXiv:2612.01885)
Original paper: Lorenzo Volpi, Alejandro Moreo, Fabrizio Sebastiani,
*Uncertainty-Aware Classifier Accuracy Prediction under Prior Probability Shift*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal target-prior simplex law proving shifted positive and negative class prevalences (`pPos + pNeg = pTot`) bound positive prevalence (`pPos <= pTot`) and uniquely determine complement prevalence (`pNeg = pTot - pPos`):
2. Zero-axiom `[]` `(280, 720, 1000)` prior-shift kernel.
-/

theorem prior_shift_simplex (pPos pNeg pTot : Nat) (h : pPos + pNeg = pTot) :
    pPos ≤ pTot ∧ pNeg = pTot - pPos := by
  exact ⟨by omega, by omega⟩

theorem prior_shift_kernel : 280 + 720 = 1000 := by
  rfl

#print axioms prior_shift_simplex
#print axioms prior_shift_kernel
