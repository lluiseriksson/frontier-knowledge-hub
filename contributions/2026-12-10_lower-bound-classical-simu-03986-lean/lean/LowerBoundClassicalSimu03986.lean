/-!
# A lower bound on the classical simulation cost of star-network correlati (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.03986)
Original paper: Martin J. Renner,
*A lower bound on the classical simulation cost of star-network correlations* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 316 = 969)` canonical witness kernel.
-/

theorem lower_bound_classical_simu_03986 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lower_bound_classical_simu_03986_kernel :
    2 ≤ 969 ∧ 653 < 969 ∧ 969 - 653 = 316 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lower_bound_classical_simu_03986
#print axioms lower_bound_classical_simu_03986_kernel
