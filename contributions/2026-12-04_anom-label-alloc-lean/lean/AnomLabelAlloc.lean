/-!
# Anomaly-Label Budget Reallocation Conservation (arXiv:2612.01629)
Original paper: Alexander Apartsin, Yehudit Aperstein,
*Few Anomaly Labels Are Better Spent on Training Than on Detector Selection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal label-budget conservation proving shifting `d <= nSel` scarce anomaly labels from detector selection into model training preserves total annotation budget (`(nTrain + d) + (nSel - d) = nTrain + nSel`):
2. Zero-axiom `[]` `(12, 8, 5)` anomaly-label kernel.
-/

theorem anom_label_rebal (nTrain nSel d : Nat) (h : d ≤ nSel) :
    (nTrain + d) + (nSel - d) = nTrain + nSel := by
  omega

theorem anom_label_kernel : (12 + 5) + (8 - 5) = 20 ∧ 12 + 8 = 20 := by
  exact ⟨rfl, rfl⟩

#print axioms anom_label_rebal
#print axioms anom_label_kernel
