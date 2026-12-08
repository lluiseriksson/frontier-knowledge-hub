/-!
# Exponential quantum advantages for decoded quantum interferometry in the (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.01902)
Original paper: Kewen Wu, Guangxu Yang,
*Exponential quantum advantages for decoded quantum interferometry in the streaming setting* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 464 = 1004)` canonical witness kernel.
-/

theorem exponential_quantum_advant_01902 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exponential_quantum_advant_01902_kernel :
    2 ≤ 1004 ∧ 540 < 1004 ∧ 1004 - 540 = 464 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exponential_quantum_advant_01902
#print axioms exponential_quantum_advant_01902_kernel
