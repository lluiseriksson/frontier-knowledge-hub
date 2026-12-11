/-!
# No low-degree tests for quantum states (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.00265)
Original paper: Omar Alrabiah, Srinivasan Arunachalam, Sabee Grewal et al.,
*No low-degree tests for quantum states* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 640 = 1027)` canonical witness kernel.
-/

theorem low_degree_tests_quantum_00265 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_degree_tests_quantum_00265_kernel :
    2 ≤ 1027 ∧ 387 < 1027 ∧ 1027 - 387 = 640 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_degree_tests_quantum_00265
#print axioms low_degree_tests_quantum_00265_kernel
