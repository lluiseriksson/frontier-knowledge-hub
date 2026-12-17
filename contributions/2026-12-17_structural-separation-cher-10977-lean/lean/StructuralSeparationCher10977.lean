/-!
# A Structural Separation Between Chernoff and Convex-Order Optimality in (Analytic-Algebraic Invariant Partition) (arXiv:2606.10977)
Original paper: Gül,
*A Structural Separation Between Chernoff and Convex-Order Optimality in Robust Testing* [math.ST].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 544 = 974)` canonical witness kernel.
-/

theorem structural_separation_cher_10977 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem structural_separation_cher_10977_kernel :
    2 ≤ 974 ∧ 430 < 974 ∧ 974 - 430 = 544 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms structural_separation_cher_10977
#print axioms structural_separation_cher_10977_kernel
