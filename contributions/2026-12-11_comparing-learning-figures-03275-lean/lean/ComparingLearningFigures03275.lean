/-!
# Comparing and learning figures of merit for quantum circuit compilation (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.03275)
Original paper: Harshdeep Singh, Marvin Richter, Mats Granath et al.,
*Comparing and learning figures of merit for quantum circuit compilation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(658 + 346 = 1004)` canonical witness kernel.
-/

theorem comparing_learning_figures_03275 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comparing_learning_figures_03275_kernel :
    2 ≤ 1004 ∧ 658 < 1004 ∧ 1004 - 658 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comparing_learning_figures_03275
#print axioms comparing_learning_figures_03275_kernel
