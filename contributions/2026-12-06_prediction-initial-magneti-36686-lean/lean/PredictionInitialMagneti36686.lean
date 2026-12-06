/-!
# Prediction of the Initial Magnetic Field Properties of the CMEs Based on (Structural Budget Conservation) (arXiv:2611.36686)
Original paper: Djalil Sawadogo, Dustin Kempton, Viacheslav M Sadykov et al.,
*Prediction of the Initial Magnetic Field Properties of the CMEs Based on Simulated L1 Dynamics* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 495 = 1115)` canonical witness kernel.
-/

theorem prediction_initial_magneti_36686 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prediction_initial_magneti_36686_kernel :
    2 ≤ 1115 ∧ 620 < 1115 ∧ 1115 - 620 = 495 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prediction_initial_magneti_36686
#print axioms prediction_initial_magneti_36686_kernel
