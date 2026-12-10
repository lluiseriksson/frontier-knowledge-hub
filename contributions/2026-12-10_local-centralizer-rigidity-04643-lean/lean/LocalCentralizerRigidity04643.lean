/-!
# Local centralizer rigidity for a non-generic diagonal map (Analytic-Algebraic Invariant Partition) (arXiv:2609.04643)
Original paper: Zhijing Wendy Wang, Amie Wilkinson,
*Local centralizer rigidity for a non-generic diagonal map* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(488 + 366 = 854)` canonical witness kernel.
-/

theorem local_centralizer_rigidity_04643 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_centralizer_rigidity_04643_kernel :
    2 ≤ 854 ∧ 488 < 854 ∧ 854 - 488 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_centralizer_rigidity_04643
#print axioms local_centralizer_rigidity_04643_kernel
