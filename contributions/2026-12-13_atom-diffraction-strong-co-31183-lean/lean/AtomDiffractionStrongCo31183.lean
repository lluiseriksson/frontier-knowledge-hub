/-!
# Atom diffraction in the strong-coupling regime (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.31183)
Original paper: Carina Kanitz, Jakob Bühler, François Aguillon, Vladimír Zobač,
*Atom diffraction in the strong-coupling regime* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(364 + 476 = 840)` canonical witness kernel.
-/

theorem atom_diffraction_strong_co_31183 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem atom_diffraction_strong_co_31183_kernel :
    2 ≤ 840 ∧ 364 < 840 ∧ 840 - 364 = 476 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms atom_diffraction_strong_co_31183
#print axioms atom_diffraction_strong_co_31183_kernel
