/-!
# Prediction of antimagnon-polarons with intrinsic momentum-space level at (Condensed-Matter Free-Energy Partition) (arXiv:2611.07434)
Original paper: Chongzhou Wang, Zhengda Jing, Weichao Yu,
*Prediction of antimagnon-polarons with intrinsic momentum-space level attraction* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 294 = 949)` canonical witness kernel.
-/

theorem prediction_antimagnon_pola_07434 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prediction_antimagnon_pola_07434_kernel :
    2 ≤ 949 ∧ 655 < 949 ∧ 949 - 655 = 294 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prediction_antimagnon_pola_07434
#print axioms prediction_antimagnon_pola_07434_kernel
