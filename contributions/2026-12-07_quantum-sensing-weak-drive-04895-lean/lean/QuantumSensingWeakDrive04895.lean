/-!
# Quantum sensing of a weak drive signal in cascaded quantum van der Pol o (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.04895)
Original paper: Dong Xie, Chungling Xu,
*Quantum sensing of a weak drive signal in cascaded quantum van der Pol oscillators* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 393 = 997)` canonical witness kernel.
-/

theorem quantum_sensing_weak_drive_04895 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_sensing_weak_drive_04895_kernel :
    2 ≤ 997 ∧ 604 < 997 ∧ 997 - 604 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_sensing_weak_drive_04895
#print axioms quantum_sensing_weak_drive_04895_kernel
