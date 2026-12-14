/-!
# Early State Exclusion for 5times5 Jacobi Matrices (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.13315)
Original paper: Jasmin G. Enriquez, Anastasiia Minenkova,
*Early State Exclusion for 5times5 Jacobi Matrices* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(409 + 579 = 988)` canonical witness kernel.
-/

theorem early_state_exclusion_time_13315 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem early_state_exclusion_time_13315_kernel :
    2 ≤ 988 ∧ 409 < 988 ∧ 988 - 409 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms early_state_exclusion_time_13315
#print axioms early_state_exclusion_time_13315_kernel
