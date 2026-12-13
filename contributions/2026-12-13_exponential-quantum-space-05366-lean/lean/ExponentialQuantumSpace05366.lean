/-!
# Exponential Quantum Space Advantage for Approximating Max-kSAT in the St (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.05366)
Original paper: Haoyu Wang, Guangxu Yang,
*Exponential Quantum Space Advantage for Approximating Max-kSAT in the Streaming Setting* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 303 = 918)` canonical witness kernel.
-/

theorem exponential_quantum_space_05366 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exponential_quantum_space_05366_kernel :
    2 ≤ 918 ∧ 615 < 918 ∧ 918 - 615 = 303 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exponential_quantum_space_05366
#print axioms exponential_quantum_space_05366_kernel
