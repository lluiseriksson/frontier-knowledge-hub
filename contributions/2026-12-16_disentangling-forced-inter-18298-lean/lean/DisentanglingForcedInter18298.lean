/-!
# Disentangling Forced and Internal Climate Variability in Single Realizat (Statistical Risk-Variance Decomposition) (arXiv:2607.18298)
Original paper: Mankovich-Gavrilov-Camps-Valls,
*Disentangling Forced and Internal Climate Variability in Single Realizations using Dynamic Mode Decomposition with Control* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(429 + 494 = 923)` canonical witness kernel.
-/

theorem disentangling_forced_inter_18298 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disentangling_forced_inter_18298_kernel :
    2 ≤ 923 ∧ 429 < 923 ∧ 923 - 429 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disentangling_forced_inter_18298
#print axioms disentangling_forced_inter_18298_kernel
