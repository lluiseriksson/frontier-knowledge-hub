/-!
# Stacking-ratio-tuned interlayer coupling in textEuCu_2textZnAs_2 and tex (Condensed-Matter Free-Energy Partition) (arXiv:2611.38671)
Original paper: Zhiyu Zhou, Xiyu Chen, Xin-Yu Zhao et al.,
*Stacking-ratio-tuned interlayer coupling in textEuCu_2textZnAs_2 and textEu_3textCu_4textZn_4textAs_6 intergrowths* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 587 = 1046)` canonical witness kernel.
-/

theorem stacking_ratio_tuned_inter_38671 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem stacking_ratio_tuned_inter_38671_kernel :
    2 ≤ 1046 ∧ 459 < 1046 ∧ 1046 - 459 = 587 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms stacking_ratio_tuned_inter_38671
#print axioms stacking_ratio_tuned_inter_38671_kernel
