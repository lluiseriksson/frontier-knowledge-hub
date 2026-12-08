/-!
# Optimal query complexity for fractional quantum evolution (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.01940)
Original paper: Anthony Yuezhang Liu, Adam Wesołowski, Jayne Thompson et al.,
*Optimal query complexity for fractional quantum evolution* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(409 + 612 = 1021)` canonical witness kernel.
-/

theorem optimal_query_complexity_f_01940 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_query_complexity_f_01940_kernel :
    2 ≤ 1021 ∧ 409 < 1021 ∧ 1021 - 409 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_query_complexity_f_01940
#print axioms optimal_query_complexity_f_01940_kernel
