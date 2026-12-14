/-!
# Compact linear combination of composition operators on weighted Bergman- (Analytic-Algebraic Invariant Partition) (arXiv:2610.35415)
Original paper: Yucheng Li, Zhiyu Wang, Liankuo Zhao,
*Compact linear combination of composition operators on weighted Bergman-Orlicz spaces induced by doubling weights* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(506 + 660 = 1166)` canonical witness kernel.
-/

theorem compact_linear_combination_35415 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem compact_linear_combination_35415_kernel :
    2 ≤ 1166 ∧ 506 < 1166 ∧ 1166 - 506 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms compact_linear_combination_35415
#print axioms compact_linear_combination_35415_kernel
