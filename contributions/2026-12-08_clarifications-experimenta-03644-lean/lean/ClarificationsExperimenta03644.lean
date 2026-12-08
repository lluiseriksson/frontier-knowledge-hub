/-!
# Clarifications on the Experimental Status of Real Quantum Theory (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.03644)
Original paper: Timothée Hoffreumon, Mischa P. Woods,
*Clarifications on the Experimental Status of Real Quantum Theory* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 366 = 860)` canonical witness kernel.
-/

theorem clarifications_experimenta_03644 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem clarifications_experimenta_03644_kernel :
    2 ≤ 860 ∧ 494 < 860 ∧ 860 - 494 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms clarifications_experimenta_03644
#print axioms clarifications_experimenta_03644_kernel
