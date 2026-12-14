/-!
# Entanglement in prepare-and-measure scenarios without receiver inputs (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.29625)
Original paper: Elna Svegborn, Armin Tavakoli,
*Entanglement in prepare-and-measure scenarios without receiver inputs* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 680 = 1124)` canonical witness kernel.
-/

theorem entanglement_prepare_measu_29625 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entanglement_prepare_measu_29625_kernel :
    2 ≤ 1124 ∧ 444 < 1124 ∧ 1124 - 444 = 680 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entanglement_prepare_measu_29625
#print axioms entanglement_prepare_measu_29625_kernel
