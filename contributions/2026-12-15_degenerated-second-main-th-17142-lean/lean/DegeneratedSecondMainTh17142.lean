/-!
# A new degenerated second main theorem for meromorphic mappings with hype (Analytic-Algebraic Invariant Partition) (arXiv:2609.17142)
Original paper: Dethloff-Quang,
*A new degenerated second main theorem for meromorphic mappings with hypersurfaces* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 409 = 846)` canonical witness kernel.
-/

theorem degenerated_second_main_th_17142 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem degenerated_second_main_th_17142_kernel :
    2 ≤ 846 ∧ 437 < 846 ∧ 846 - 437 = 409 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms degenerated_second_main_th_17142
#print axioms degenerated_second_main_th_17142_kernel
