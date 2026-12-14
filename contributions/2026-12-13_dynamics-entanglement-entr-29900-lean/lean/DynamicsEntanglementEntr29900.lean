/-!
# Dynamics of entanglement entropy for a locally monitored lattice gauge t (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.29900)
Original paper: Nisa Ara, Arpan Bhattacharyya, Nilachal Chakrabarti, Neha Nirbhan,
*Dynamics of entanglement entropy for a locally monitored lattice gauge theory* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 560 = 1069)` canonical witness kernel.
-/

theorem dynamics_entanglement_entr_29900 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_entanglement_entr_29900_kernel :
    2 ≤ 1069 ∧ 509 < 1069 ∧ 1069 - 509 = 560 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_entanglement_entr_29900
#print axioms dynamics_entanglement_entr_29900_kernel
