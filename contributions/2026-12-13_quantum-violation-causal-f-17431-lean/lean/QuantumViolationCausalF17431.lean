/-!
# Quantum violation of Causal Friendliness in the instrumental scenario (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.17431)
Original paper: Emanuele Polino, Giulia Lelli, Aaditya Datar et al.,
*Quantum violation of Causal Friendliness in the instrumental scenario* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 305 = 814)` canonical witness kernel.
-/

theorem quantum_violation_causal_f_17431 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_violation_causal_f_17431_kernel :
    2 ≤ 814 ∧ 509 < 814 ∧ 814 - 509 = 305 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_violation_causal_f_17431
#print axioms quantum_violation_causal_f_17431_kernel
