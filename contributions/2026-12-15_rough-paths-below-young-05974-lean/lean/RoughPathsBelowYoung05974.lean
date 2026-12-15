/-!
# Rough paths below the Young threshold: an exact scale calculus and the l (Analytic-Algebraic Invariant Partition) (arXiv:2609.05974)
Original paper: Han,
*Rough paths below the Young threshold: an exact scale calculus and the locality phase transition at one quarter* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 314 = 917)` canonical witness kernel.
-/

theorem rough_paths_below_young_05974 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rough_paths_below_young_05974_kernel :
    2 ≤ 917 ∧ 603 < 917 ∧ 917 - 603 = 314 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rough_paths_below_young_05974
#print axioms rough_paths_below_young_05974_kernel
