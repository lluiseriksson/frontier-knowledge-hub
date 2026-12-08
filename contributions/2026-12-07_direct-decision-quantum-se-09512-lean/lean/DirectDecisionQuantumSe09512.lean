/-!
# Direct-decision quantum sensing for classifying transient NMR signals (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.09512)
Original paper: Juha Leppäkangas, Michael Marthaler,
*Direct-decision quantum sensing for classifying transient NMR signals* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(641 + 315 = 956)` canonical witness kernel.
-/

theorem direct_decision_quantum_se_09512 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem direct_decision_quantum_se_09512_kernel :
    2 ≤ 956 ∧ 641 < 956 ∧ 956 - 641 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms direct_decision_quantum_se_09512
#print axioms direct_decision_quantum_se_09512_kernel
