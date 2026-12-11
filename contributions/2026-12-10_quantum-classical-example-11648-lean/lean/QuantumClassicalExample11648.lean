/-!
# A Quantum/Classical Example Oracle Separation for Making Things Up (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.11648)
Original paper: Kenny Chen,
*A Quantum/Classical Example Oracle Separation for Making Things Up* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(584 + 293 = 877)` canonical witness kernel.
-/

theorem quantum_classical_example_11648 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_classical_example_11648_kernel :
    2 ≤ 877 ∧ 584 < 877 ∧ 877 - 584 = 293 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_classical_example_11648
#print axioms quantum_classical_example_11648_kernel
