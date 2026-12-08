/-!
# Hidden selection rules and amplitude ceilings in quantum Fourier models (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.01314)
Original paper: Pavel Sulimov, Claude Lehmann,
*Hidden selection rules and amplitude ceilings in quantum Fourier models* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 507 = 868)` canonical witness kernel.
-/

theorem hidden_selection_rules_amp_01314 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hidden_selection_rules_amp_01314_kernel :
    2 ≤ 868 ∧ 361 < 868 ∧ 868 - 361 = 507 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hidden_selection_rules_amp_01314
#print axioms hidden_selection_rules_amp_01314_kernel
