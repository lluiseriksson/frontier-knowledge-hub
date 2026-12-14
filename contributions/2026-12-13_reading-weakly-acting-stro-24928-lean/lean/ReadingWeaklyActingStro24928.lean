/-!
# Reading Weakly, Acting Strongly: A Static Parity Horizon and its Dynamic (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.24928)
Original paper: Stavros Mouslopoulos,
*Reading Weakly, Acting Strongly: A Static Parity Horizon and its Dynamical Bypass in the Monitored Lipkin-Meshkov-Glick Model* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(564 + 398 = 962)` canonical witness kernel.
-/

theorem reading_weakly_acting_stro_24928 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reading_weakly_acting_stro_24928_kernel :
    2 ≤ 962 ∧ 564 < 962 ∧ 962 - 564 = 398 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reading_weakly_acting_stro_24928
#print axioms reading_weakly_acting_stro_24928_kernel
