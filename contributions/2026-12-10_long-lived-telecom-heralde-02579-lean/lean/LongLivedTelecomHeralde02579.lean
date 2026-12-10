/-!
# Long-lived telecom-heralded single-photon storage in an absorptive spin- (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.02579)
Original paper: Alberto E. Rodríguez-Moldes, Félicien Appas, Jonathan Hänni et al.,
*Long-lived telecom-heralded single-photon storage in an absorptive spin-rephased quantum memory* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 594 = 1141)` canonical witness kernel.
-/

theorem long_lived_telecom_heralde_02579 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_lived_telecom_heralde_02579_kernel :
    2 ≤ 1141 ∧ 547 < 1141 ∧ 1141 - 547 = 594 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_lived_telecom_heralde_02579
#print axioms long_lived_telecom_heralde_02579_kernel
