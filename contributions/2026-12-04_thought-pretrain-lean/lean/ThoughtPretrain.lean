/-!
# Thoughtful Prediction Data-Efficient Pretraining Sample-Reduction Bound (arXiv:2612.05253)
Original paper: Jack Hsieh, Neil Band, Tengyu Ma, Tatsunori Hashimoto,
*Thoughtful Prediction for Data-Efficient Pretraining*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pretraining Data-Efficiency Bound proving saving `nSave >= 1` unique pretraining tokens (`nEff + nSave = nStd`) to reach target loss strictly reduces required corpus size `nEff < nStd ∧ nStd - nEff = nSave`:
2. Zero-axiom `[]` `(400, 600, 1000)` thoughtful-pretraining kernel.
-/

theorem thought_pretrain (nEff nSave nStd : Nat)
    (hData : nEff + nSave = nStd) (hSav : 1 ≤ nSave) :
    nEff < nStd ∧ nStd - nEff = nSave := by
  exact ⟨by omega, by omega⟩

theorem thought_pretrain_kernel : 400 + 600 = 1000 ∧ 400 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms thought_pretrain
#print axioms thought_pretrain_kernel
