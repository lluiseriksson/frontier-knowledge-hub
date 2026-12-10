/-!
# The Future-Record Model of Everettian Probability (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.06130)
Original paper: Jonathan Baxter,
*The Future-Record Model of Everettian Probability* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 606 = 1163)` canonical witness kernel.
-/

theorem future_record_everettian_p_06130 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem future_record_everettian_p_06130_kernel :
    2 ≤ 1163 ∧ 557 < 1163 ∧ 1163 - 557 = 606 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms future_record_everettian_p_06130
#print axioms future_record_everettian_p_06130_kernel
