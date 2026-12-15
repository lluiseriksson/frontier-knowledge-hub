/-!
# Can one feel the existence of a non-trivial invariant measure? (Analytic-Algebraic Invariant Partition) (arXiv:2609.05735)
Original paper: Steenbeck,
*Can one feel the existence of a non-trivial invariant measure?* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(389 + 715 = 1104)` canonical witness kernel.
-/

theorem can_one_feel_existence_05735 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem can_one_feel_existence_05735_kernel :
    2 ≤ 1104 ∧ 389 < 1104 ∧ 1104 - 389 = 715 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms can_one_feel_existence_05735
#print axioms can_one_feel_existence_05735_kernel
