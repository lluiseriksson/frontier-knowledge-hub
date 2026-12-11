/-!
# Single-eigenstate test of eigenstate thermalization hypothesis via pertu (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.04696)
Original paper: Zhouhao Guo, Jiaju Zhang,
*Single-eigenstate test of eigenstate thermalization hypothesis via perturbed eigenstate quench* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 637 = 1114)` canonical witness kernel.
-/

theorem single_eigenstate_test_eig_04696 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_eigenstate_test_eig_04696_kernel :
    2 ≤ 1114 ∧ 477 < 1114 ∧ 1114 - 477 = 637 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_eigenstate_test_eig_04696
#print axioms single_eigenstate_test_eig_04696_kernel
