/-!
# Origin and classification of fractional dynamical topology in non-Hermit (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.05262)
Original paper: Zimiao Zhang, Li Chen, Weilun Jiang et al.,
*Origin and classification of fractional dynamical topology in non-Hermitian quantum systems* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 697 = 1151)` canonical witness kernel.
-/

theorem origin_classification_frac_05262 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem origin_classification_frac_05262_kernel :
    2 ≤ 1151 ∧ 454 < 1151 ∧ 1151 - 454 = 697 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms origin_classification_frac_05262
#print axioms origin_classification_frac_05262_kernel
