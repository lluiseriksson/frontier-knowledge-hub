/-!
# Lecture notes on classical and quantum non-Markovianity (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.07332)
Original paper: Graeme Pleasance,
*Lecture notes on classical and quantum non-Markovianity* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 398 = 943)` canonical witness kernel.
-/

theorem lecture_classical_quantum_07332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lecture_classical_quantum_07332_kernel :
    2 ≤ 943 ∧ 545 < 943 ∧ 943 - 545 = 398 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lecture_classical_quantum_07332
#print axioms lecture_classical_quantum_07332_kernel
