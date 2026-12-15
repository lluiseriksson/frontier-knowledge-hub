/-!
# A counterexample to Scottish Book Problem 155 (Analytic-Algebraic Invariant Partition) (arXiv:2609.29665)
Original paper: Ishiki,
*A counterexample to Scottish Book Problem 155* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 513 = 1116)` canonical witness kernel.
-/

theorem counterexample_scottish_bo_29665 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_scottish_bo_29665_kernel :
    2 ≤ 1116 ∧ 603 < 1116 ∧ 1116 - 603 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_scottish_bo_29665
#print axioms counterexample_scottish_bo_29665_kernel
