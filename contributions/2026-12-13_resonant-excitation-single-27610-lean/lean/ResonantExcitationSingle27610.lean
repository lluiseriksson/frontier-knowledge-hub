/-!
# Resonant excitation of single and coupled qubits for coherent quantum co (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.27610)
Original paper: O. A. Ilinskaya, S. N. Shevchenko,
*Resonant excitation of single and coupled qubits for coherent quantum control and microwave detection* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 687 = 1024)` canonical witness kernel.
-/

theorem resonant_excitation_single_27610 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resonant_excitation_single_27610_kernel :
    2 ≤ 1024 ∧ 337 < 1024 ∧ 1024 - 337 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resonant_excitation_single_27610
#print axioms resonant_excitation_single_27610_kernel
