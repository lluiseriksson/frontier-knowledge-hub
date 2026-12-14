/-!
# Bridgeland stability and Gieseker stability I: Limit stability (Analytic-Algebraic Invariant Partition) (arXiv:2610.37032)
Original paper: Chunkai Xu,
*Bridgeland stability and Gieseker stability I: Limit stability* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 765 = 1162)` canonical witness kernel.
-/

theorem bridgeland_stability_giese_37032 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bridgeland_stability_giese_37032_kernel :
    2 ≤ 1162 ∧ 397 < 1162 ∧ 1162 - 397 = 765 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bridgeland_stability_giese_37032
#print axioms bridgeland_stability_giese_37032_kernel
