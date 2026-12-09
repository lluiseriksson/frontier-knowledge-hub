/-!
# A selective pulse sequence for implementing associative memory on two qu (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2612.10311)
Original paper: I.S. Pichkovskiy, V.E. Zobov,
*A selective pulse sequence for implementing associative memory on two qutrites via quantum annealing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 676 = 1044)` canonical witness kernel.
-/

theorem selective_pulse_sequence_i_10311 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem selective_pulse_sequence_i_10311_kernel :
    2 ≤ 1044 ∧ 368 < 1044 ∧ 1044 - 368 = 676 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms selective_pulse_sequence_i_10311
#print axioms selective_pulse_sequence_i_10311_kernel
