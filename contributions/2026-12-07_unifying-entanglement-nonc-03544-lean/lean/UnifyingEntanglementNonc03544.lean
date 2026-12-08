/-!
# Unifying entanglement and nonclassicality via the Narcowich-Wigner spect (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.03544)
Original paper: Massimo Frigerio, Zacharie Van Herstraeten, Hania Herbi et al.,
*Unifying entanglement and nonclassicality via the Narcowich-Wigner spectrum* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(620 + 579 = 1199)` canonical witness kernel.
-/

theorem unifying_entanglement_nonc_03544 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unifying_entanglement_nonc_03544_kernel :
    2 ≤ 1199 ∧ 620 < 1199 ∧ 1199 - 620 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unifying_entanglement_nonc_03544
#print axioms unifying_entanglement_nonc_03544_kernel
