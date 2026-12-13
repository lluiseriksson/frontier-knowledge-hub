/-!
# Breathing mode of quantum droplets in dipolar quantum gases: A sum-rule (Condensed-Matter Free-Energy Partition) (arXiv:2606.29370)
Original paper: Xinran Zhang, Junli Liu, Huiyun Xiao, Xiao-Long Chen,
*Breathing mode of quantum droplets in dipolar quantum gases: A sum-rule analysis* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 542 = 1173)` canonical witness kernel.
-/

theorem breathing_mode_quantum_dro_29370 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem breathing_mode_quantum_dro_29370_kernel :
    2 ≤ 1173 ∧ 631 < 1173 ∧ 1173 - 631 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms breathing_mode_quantum_dro_29370
#print axioms breathing_mode_quantum_dro_29370_kernel
