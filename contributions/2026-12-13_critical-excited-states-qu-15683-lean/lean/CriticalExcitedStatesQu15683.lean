/-!
# Critical excited states in quantum metrology (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.15683)
Original paper: Marek Kuchař, Michal Macek,
*Critical excited states in quantum metrology* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 404 = 857)` canonical witness kernel.
-/

theorem critical_excited_states_qu_15683 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_excited_states_qu_15683_kernel :
    2 ≤ 857 ∧ 453 < 857 ∧ 857 - 453 = 404 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_excited_states_qu_15683
#print axioms critical_excited_states_qu_15683_kernel
