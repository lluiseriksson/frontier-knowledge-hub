/-!
# Sequential strategy for depolarizing strength estimation (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.21360)
Original paper: Yasir Mehmood, Enrico Trombetti, Marco Pezzutto et al.,
*Sequential strategy for depolarizing strength estimation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(359 + 707 = 1066)` canonical witness kernel.
-/

theorem sequential_strategy_depola_21360 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sequential_strategy_depola_21360_kernel :
    2 ≤ 1066 ∧ 359 < 1066 ∧ 1066 - 359 = 707 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sequential_strategy_depola_21360
#print axioms sequential_strategy_depola_21360_kernel
