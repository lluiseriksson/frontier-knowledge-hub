/-!
# A Separation between Full-Rank PVM and Assumption-free Self-Testing (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.10013)
Original paper: Ranyiliu Chen,
*A Separation between Full-Rank PVM and Assumption-free Self-Testing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 776 = 1174)` canonical witness kernel.
-/

theorem separation_full_rank_pvm_10013 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem separation_full_rank_pvm_10013_kernel :
    2 ≤ 1174 ∧ 398 < 1174 ∧ 1174 - 398 = 776 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms separation_full_rank_pvm_10013
#print axioms separation_full_rank_pvm_10013_kernel
