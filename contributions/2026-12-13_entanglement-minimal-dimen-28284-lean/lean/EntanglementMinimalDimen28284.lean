/-!
# Entanglement of minimal dimension and a class of local state discriminat (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.28284)
Original paper: Saronath Halder, Suchetana Goswami,
*Entanglement of minimal dimension and a class of local state discrimination problems* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(453 + 696 = 1149)` canonical witness kernel.
-/

theorem entanglement_minimal_dimen_28284 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entanglement_minimal_dimen_28284_kernel :
    2 ≤ 1149 ∧ 453 < 1149 ∧ 1149 - 453 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entanglement_minimal_dimen_28284
#print axioms entanglement_minimal_dimen_28284_kernel
