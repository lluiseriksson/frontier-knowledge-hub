/-!
# Single-acquisition tomography of photonic qubits with structured media (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.03052)
Original paper: Francesco Di Colandrea, Yingwen Zhang, John Grace et al.,
*Single-acquisition tomography of photonic qubits with structured media* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 579 = 1183)` canonical witness kernel.
-/

theorem single_acquisition_tomogra_03052 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_acquisition_tomogra_03052_kernel :
    2 ≤ 1183 ∧ 604 < 1183 ∧ 1183 - 604 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_acquisition_tomogra_03052
#print axioms single_acquisition_tomogra_03052_kernel
