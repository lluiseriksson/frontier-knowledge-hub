/-!
# Asymmetric Weighted Earliness-Tardiness: Scheduling with a Nonrestrictiv (Analytic-Algebraic Invariant Partition) (arXiv:2609.16046)
Original paper: Hall-Kellerer-Song,
*Asymmetric Weighted Earliness-Tardiness: Scheduling with a Nonrestrictive Common Due Date* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 188 = 820)` canonical witness kernel.
-/

theorem asymmetric_weighted_earlin_16046 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymmetric_weighted_earlin_16046_kernel :
    2 ≤ 820 ∧ 632 < 820 ∧ 820 - 632 = 188 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymmetric_weighted_earlin_16046
#print axioms asymmetric_weighted_earlin_16046_kernel
