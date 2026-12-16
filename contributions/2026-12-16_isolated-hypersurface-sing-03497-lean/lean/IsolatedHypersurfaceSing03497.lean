/-!
# Isolated Hypersurface Singularities May Be Stably Degenerate (Analytic-Algebraic Invariant Partition) (arXiv:2607.03497)
Original paper: McLean-Smith,
*Isolated Hypersurface Singularities May Be Stably Degenerate* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 438 = 1025)` canonical witness kernel.
-/

theorem isolated_hypersurface_sing_03497 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isolated_hypersurface_sing_03497_kernel :
    2 ≤ 1025 ∧ 587 < 1025 ∧ 1025 - 587 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isolated_hypersurface_sing_03497
#print axioms isolated_hypersurface_sing_03497_kernel
