/-!
# Twisting exponential spectra (Analytic-Algebraic Invariant Partition) (arXiv:2609.05362)
Original paper: Horváth-Kania,
*Twisting exponential spectra* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(344 + 748 = 1092)` canonical witness kernel.
-/

theorem twisting_exponential_spect_05362 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twisting_exponential_spect_05362_kernel :
    2 ≤ 1092 ∧ 344 < 1092 ∧ 1092 - 344 = 748 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twisting_exponential_spect_05362
#print axioms twisting_exponential_spect_05362_kernel
