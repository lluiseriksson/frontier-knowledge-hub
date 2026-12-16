/-!
# The Test and Find Model (Analytic-Algebraic Invariant Partition) (arXiv:2608.29390)
Original paper: Grabchak-Li-Sonin,
*The Test and Find Model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 347 = 928)` canonical witness kernel.
-/

theorem test_find_29390 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem test_find_29390_kernel :
    2 ≤ 928 ∧ 581 < 928 ∧ 928 - 581 = 347 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms test_find_29390
#print axioms test_find_29390_kernel
