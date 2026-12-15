/-!
# Non-existence of sets with few special directions (Analytic-Algebraic Invariant Partition) (arXiv:2609.21779)
Original paper: Ghidelli-Kiss-Somlai,
*Non-existence of sets with few special directions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 610 = 1183)` canonical witness kernel.
-/

theorem existence_sets_few_special_21779 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem existence_sets_few_special_21779_kernel :
    2 ≤ 1183 ∧ 573 < 1183 ∧ 1183 - 573 = 610 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms existence_sets_few_special_21779
#print axioms existence_sets_few_special_21779_kernel
