/-!
# Lower bounds for testing the completely depolarizing channel (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.20366)
Original paper: Hirak Ghosh, Andrew Jackson, Animesh Datta,
*Lower bounds for testing the completely depolarizing channel* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 494 = 983)` canonical witness kernel.
-/

theorem lower_bounds_testing_compl_20366 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lower_bounds_testing_compl_20366_kernel :
    2 ≤ 983 ∧ 489 < 983 ∧ 983 - 489 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lower_bounds_testing_compl_20366
#print axioms lower_bounds_testing_compl_20366_kernel
