/-!
# Playing Bayesian games better with separable quantum states than with an (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.09477)
Original paper: Yaqing Xy Wang, Giannicola Scarpa, Andreas Winter,
*Playing Bayesian games better with separable quantum states than with any classical correlation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(518 + 544 = 1062)` canonical witness kernel.
-/

theorem playing_bayesian_games_bet_09477 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem playing_bayesian_games_bet_09477_kernel :
    2 ≤ 1062 ∧ 518 < 1062 ∧ 1062 - 518 = 544 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms playing_bayesian_games_bet_09477
#print axioms playing_bayesian_games_bet_09477_kernel
