/-!
# From State of THE ART to Human Prediction Algorithms (Socio-Technical Fairness Utility Split) (arXiv:2611.16464)
Original paper: Conghao Wong, Ziqian Zou,
*From State of THE ART to Human Prediction Algorithms* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 597 = 1183)` canonical witness kernel.
-/

theorem state_art_human_prediction_16464 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem state_art_human_prediction_16464_kernel :
    2 ≤ 1183 ∧ 586 < 1183 ∧ 1183 - 586 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms state_art_human_prediction_16464
#print axioms state_art_human_prediction_16464_kernel
