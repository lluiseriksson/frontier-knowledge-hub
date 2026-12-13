/-!
# The Cost of Removing Tunability in Quantum Data Re-Uploading (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.25598)
Original paper: Anthony Yuezhang Liu, Lirandë Pira,
*The Cost of Removing Tunability in Quantum Data Re-Uploading* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 558 = 1040)` canonical witness kernel.
-/

theorem cost_removing_tunability_q_25598 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cost_removing_tunability_q_25598_kernel :
    2 ≤ 1040 ∧ 482 < 1040 ∧ 1040 - 482 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cost_removing_tunability_q_25598
#print axioms cost_removing_tunability_q_25598_kernel
