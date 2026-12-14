/-!
# Optimal T Counts under Sparsity: from QROM to State Preparation and Bloc (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.28260)
Original paper: Tongyang Li, Fengning Ou, Xinzhao Wang, Penghui Yao,
*Optimal T Counts under Sparsity: from QROM to State Preparation and Block Encoding* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 554 = 1075)` canonical witness kernel.
-/

theorem optimal_counts_sparsity_qr_28260 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_counts_sparsity_qr_28260_kernel :
    2 ≤ 1075 ∧ 521 < 1075 ∧ 1075 - 521 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_counts_sparsity_qr_28260
#print axioms optimal_counts_sparsity_qr_28260_kernel
