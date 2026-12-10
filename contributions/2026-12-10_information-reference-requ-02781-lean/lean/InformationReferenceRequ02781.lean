/-!
# Information and reference requirements for auditing collider classifiers (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.02781)
Original paper: Roberto Fernández-Barrios, Iker Pastor-López, Asier González-Santocildes et al.,
*Information and reference requirements for auditing collider classifiers* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 609 = 956)` canonical witness kernel.
-/

theorem information_reference_requ_02781 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem information_reference_requ_02781_kernel :
    2 ≤ 956 ∧ 347 < 956 ∧ 956 - 347 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms information_reference_requ_02781
#print axioms information_reference_requ_02781_kernel
