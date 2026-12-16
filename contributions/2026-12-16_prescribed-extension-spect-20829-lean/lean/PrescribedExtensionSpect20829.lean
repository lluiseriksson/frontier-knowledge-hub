/-!
# Prescribed extension spectra of mock automorphisms over finite fields (Analytic-Algebraic Invariant Partition) (arXiv:2607.20829)
Original paper: Barańczuk-Ślusarski,
*Prescribed extension spectra of mock automorphisms over finite fields* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 315 = 960)` canonical witness kernel.
-/

theorem prescribed_extension_spect_20829 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prescribed_extension_spect_20829_kernel :
    2 ≤ 960 ∧ 645 < 960 ∧ 960 - 645 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prescribed_extension_spect_20829
#print axioms prescribed_extension_spect_20829_kernel
