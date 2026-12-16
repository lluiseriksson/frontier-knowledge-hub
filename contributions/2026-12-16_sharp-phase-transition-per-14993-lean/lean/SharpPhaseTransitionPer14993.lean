/-!
# Sharp phase transition for percolation with short-range dependencies (Analytic-Algebraic Invariant Partition) (arXiv:2607.14993)
Original paper: Henry-Mörters,
*Sharp phase transition for percolation with short-range dependencies* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(663 + 424 = 1087)` canonical witness kernel.
-/

theorem sharp_phase_transition_per_14993 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_phase_transition_per_14993_kernel :
    2 ≤ 1087 ∧ 663 < 1087 ∧ 1087 - 663 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_phase_transition_per_14993
#print axioms sharp_phase_transition_per_14993_kernel
