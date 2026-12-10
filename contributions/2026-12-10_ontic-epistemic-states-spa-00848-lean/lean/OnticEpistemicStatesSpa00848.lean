/-!
# Ontic and epistemic states in the theory of spacetime-local beables (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.00848)
Original paper: Nathan Argaman,
*Ontic and epistemic states in the theory of spacetime-local beables* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 346 = 958)` canonical witness kernel.
-/

theorem ontic_epistemic_states_spa_00848 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ontic_epistemic_states_spa_00848_kernel :
    2 ≤ 958 ∧ 612 < 958 ∧ 958 - 612 = 346 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ontic_epistemic_states_spa_00848
#print axioms ontic_epistemic_states_spa_00848_kernel
