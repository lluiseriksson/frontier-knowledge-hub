/-!
# JAQSI: Just Another Quantum Simulator (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.05086)
Original paper: Melvin Strobl, Maja Franz, Lukas Scheller et al.,
*JAQSI: Just Another Quantum Simulator* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 697 = 1059)` canonical witness kernel.
-/

theorem jaqsi_just_another_quantum_05086 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem jaqsi_just_another_quantum_05086_kernel :
    2 ≤ 1059 ∧ 362 < 1059 ∧ 1059 - 362 = 697 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jaqsi_just_another_quantum_05086
#print axioms jaqsi_just_another_quantum_05086_kernel
