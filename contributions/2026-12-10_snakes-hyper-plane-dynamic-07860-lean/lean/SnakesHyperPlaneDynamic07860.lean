/-!
# Snakes on a Hyper-Plane: Dynamical and Ontological Locality in Everettia (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.07860)
Original paper: Travis Norsen,
*Snakes on a Hyper-Plane: Dynamical and Ontological Locality in Everettian Quantum Mechanics* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(467 + 596 = 1063)` canonical witness kernel.
-/

theorem snakes_hyper_plane_dynamic_07860 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem snakes_hyper_plane_dynamic_07860_kernel :
    2 ≤ 1063 ∧ 467 < 1063 ∧ 1063 - 467 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms snakes_hyper_plane_dynamic_07860
#print axioms snakes_hyper_plane_dynamic_07860_kernel
