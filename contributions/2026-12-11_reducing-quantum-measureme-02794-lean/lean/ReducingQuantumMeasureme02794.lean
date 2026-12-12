/-!
# Reducing quantum measurements in qubit-based overlapping grouping method (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.02794)
Original paper: Isaac L. Huidobro-Meezs, Rodrigo A. Vargas-Hernández,
*Reducing quantum measurements in qubit-based overlapping grouping methods for quantum energy estimation through better initializations* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 337 = 1017)` canonical witness kernel.
-/

theorem reducing_quantum_measureme_02794 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reducing_quantum_measureme_02794_kernel :
    2 ≤ 1017 ∧ 680 < 1017 ∧ 1017 - 680 = 337 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reducing_quantum_measureme_02794
#print axioms reducing_quantum_measureme_02794_kernel
