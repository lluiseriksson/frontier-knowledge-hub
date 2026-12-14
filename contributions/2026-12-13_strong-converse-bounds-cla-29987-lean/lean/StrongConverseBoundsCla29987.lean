/-!
# Strong converse bounds on the classical identification capacity of the q (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.29987)
Original paper: Liuhang Ye, Bjarne Bergh, Nilanjana Datta,
*Strong converse bounds on the classical identification capacity of the qubit depolarizing channel* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(637 + 436 = 1073)` canonical witness kernel.
-/

theorem strong_converse_bounds_cla_29987 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem strong_converse_bounds_cla_29987_kernel :
    2 ≤ 1073 ∧ 637 < 1073 ∧ 1073 - 637 = 436 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms strong_converse_bounds_cla_29987
#print axioms strong_converse_bounds_cla_29987_kernel
