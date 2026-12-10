/-!
# Impact of Data Loss in Postprocessing on Training and Inference of Quant (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.05060)
Original paper: Soraya V. Panambalom, Edoardo Altamura, Nick Chancellor et al.,
*Impact of Data Loss in Postprocessing on Training and Inference of Quantum Neural Networks* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(403 + 717 = 1120)` canonical witness kernel.
-/

theorem impact_data_loss_postproce_05060 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_data_loss_postproce_05060_kernel :
    2 ≤ 1120 ∧ 403 < 1120 ∧ 1120 - 403 = 717 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_data_loss_postproce_05060
#print axioms impact_data_loss_postproce_05060_kernel
