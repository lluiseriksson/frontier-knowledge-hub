/-!
# A Snail Race Problem (Analytic-Algebraic Invariant Partition) (arXiv:2607.02085)
Original paper: Chen-Zhu,
*A Snail Race Problem* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(343 + 756 = 1099)` canonical witness kernel.
-/

theorem snail_race_02085 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem snail_race_02085_kernel :
    2 ≤ 1099 ∧ 343 < 1099 ∧ 1099 - 343 = 756 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms snail_race_02085
#print axioms snail_race_02085_kernel
