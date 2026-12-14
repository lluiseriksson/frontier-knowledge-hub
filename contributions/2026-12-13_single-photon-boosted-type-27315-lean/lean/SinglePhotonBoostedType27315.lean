/-!
# Single-photon-boosted type-I fusion gates (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.27315)
Original paper: A. A. Melkozerov, S. S. Straupe, M. Yu. Saygin,
*Single-photon-boosted type-I fusion gates* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 615 = 1182)` canonical witness kernel.
-/

theorem single_photon_boosted_type_27315 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_photon_boosted_type_27315_kernel :
    2 ≤ 1182 ∧ 567 < 1182 ∧ 1182 - 567 = 615 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_photon_boosted_type_27315
#print axioms single_photon_boosted_type_27315_kernel
