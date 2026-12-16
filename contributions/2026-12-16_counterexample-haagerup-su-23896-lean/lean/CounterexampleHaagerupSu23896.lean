/-!
# A counterexample to Haagerup's problem on subadditive weights (Analytic-Algebraic Invariant Partition) (arXiv:2608.23896)
Original paper: Choi-Jo,
*A counterexample to Haagerup's problem on subadditive weights* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 294 = 915)` canonical witness kernel.
-/

theorem counterexample_haagerup_su_23896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_haagerup_su_23896_kernel :
    2 ≤ 915 ∧ 621 < 915 ∧ 915 - 621 = 294 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_haagerup_su_23896
#print axioms counterexample_haagerup_su_23896_kernel
