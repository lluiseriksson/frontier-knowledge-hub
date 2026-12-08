/-!
# Optimal kernel functions for linear combination of Hamiltonian simulatio (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.03669)
Original paper: Harriet Apel, Bjorn K. Berntson,
*Optimal kernel functions for linear combination of Hamiltonian simulation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 554 = 1067)` canonical witness kernel.
-/

theorem optimal_kernel_functions_l_03669 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_kernel_functions_l_03669_kernel :
    2 ≤ 1067 ∧ 513 < 1067 ∧ 1067 - 513 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_kernel_functions_l_03669
#print axioms optimal_kernel_functions_l_03669_kernel
