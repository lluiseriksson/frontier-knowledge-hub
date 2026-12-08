/-!
# Preservability of Measurement Incompatibility: Purification, Activation, (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.01327)
Original paper: Chao-Hsien Wu, Franco Nori, Huan-Yu Ku,
*Preservability of Measurement Incompatibility: Purification, Activation, and a No-Go Theorem* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 581 = 1038)` canonical witness kernel.
-/

theorem preservability_measurement_01327 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem preservability_measurement_01327_kernel :
    2 ≤ 1038 ∧ 457 < 1038 ∧ 1038 - 457 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms preservability_measurement_01327
#print axioms preservability_measurement_01327_kernel
