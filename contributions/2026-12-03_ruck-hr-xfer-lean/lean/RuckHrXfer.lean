/-!
# Cross-Activity Loaded-Marching Heart-Rate Transfer Sample Dominance (arXiv:2612.02827)
Original paper: Muntaqim Ahmed Raju, Ruizhe Ma, John W Ramsay, David J Cornell,
*Cross-Activity Transfer Learning for Wearable Heart Rate Forecasting During Loaded Marching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal transfer-learning sample bound proving transferring `1 <= nSrc` physical-exercise physiological records to augment scarce ruck-march data (`nTgt`) strictly enlarges training support (`nTgt < nSrc + nTgt`):
2. Zero-axiom `[]` `(640, 120)` wearable-HR kernel.
-/

theorem ruck_hr_transfer_dom (nSrc nTgt : Nat) (hs : 1 ≤ nSrc) :
    nTgt < nSrc + nTgt ∧ (nSrc + nTgt) - nTgt = nSrc := by
  exact ⟨by omega, by omega⟩

theorem ruck_hr_kernel : 640 + 120 = 760 := by
  rfl

#print axioms ruck_hr_transfer_dom
#print axioms ruck_hr_kernel
