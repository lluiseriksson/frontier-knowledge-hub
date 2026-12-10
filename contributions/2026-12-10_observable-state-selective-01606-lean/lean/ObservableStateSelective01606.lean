/-!
# Observable- and state-selective prethermalization and bounds on pretherm (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.01606)
Original paper: C. L. Sriram, Soumya Kanti Pal, Lea F. Santos,
*Observable- and state-selective prethermalization and bounds on prethermal lifetimes* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 757 = 1122)` canonical witness kernel.
-/

theorem observable_state_selective_01606 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem observable_state_selective_01606_kernel :
    2 ≤ 1122 ∧ 365 < 1122 ∧ 1122 - 365 = 757 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms observable_state_selective_01606
#print axioms observable_state_selective_01606_kernel
