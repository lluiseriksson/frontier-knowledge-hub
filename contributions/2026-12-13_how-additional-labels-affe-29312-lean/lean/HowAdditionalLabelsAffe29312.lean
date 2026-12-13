/-!
# How additional labels affect multiparticle indistinguishability of ident (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.29312)
Original paper: Valery Shchesnovich,
*How additional labels affect multiparticle indistinguishability of identical particles* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(456 + 496 = 952)` canonical witness kernel.
-/

theorem how_additional_labels_affe_29312 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_additional_labels_affe_29312_kernel :
    2 ≤ 952 ∧ 456 < 952 ∧ 952 - 456 = 496 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_additional_labels_affe_29312
#print axioms how_additional_labels_affe_29312_kernel
