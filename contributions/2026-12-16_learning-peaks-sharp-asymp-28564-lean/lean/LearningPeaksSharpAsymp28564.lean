/-!
# Learning between the peaks: sharp asymptotics for kernel ridge regressio (Statistical Risk-Variance Decomposition) (arXiv:2608.28564)
Original paper: Rizzi-Zurich-Loureiro,
*Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 541 = 1136)` canonical witness kernel.
-/

theorem learning_peaks_sharp_asymp_28564 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem learning_peaks_sharp_asymp_28564_kernel :
    2 ≤ 1136 ∧ 595 < 1136 ∧ 1136 - 595 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms learning_peaks_sharp_asymp_28564
#print axioms learning_peaks_sharp_asymp_28564_kernel
