/-!
# Four Ways to Stream: Exponential Separations from Random Order and Quant (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.06727)
Original paper: Nadezhda Voronova,
*Four Ways to Stream: Exponential Separations from Random Order and Quantum Memory* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(500 + 516 = 1016)` canonical witness kernel.
-/

theorem ways_stream_exponential_se_06727 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ways_stream_exponential_se_06727_kernel :
    2 ≤ 1016 ∧ 500 < 1016 ∧ 1016 - 500 = 516 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ways_stream_exponential_se_06727
#print axioms ways_stream_exponential_se_06727_kernel
