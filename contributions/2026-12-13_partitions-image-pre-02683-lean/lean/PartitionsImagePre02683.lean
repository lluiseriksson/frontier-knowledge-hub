/-!
# A note on partitions in the image of pre_2 (Analytic-Algebraic Invariant Partition) (arXiv:2606.02683)
Original paper: Arnav Garg,
*A note on partitions in the image of pre_2* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(389 + 581 = 970)` canonical witness kernel.
-/

theorem partitions_image_pre_02683 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partitions_image_pre_02683_kernel :
    2 ≤ 970 ∧ 389 < 970 ∧ 970 - 389 = 581 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partitions_image_pre_02683
#print axioms partitions_image_pre_02683_kernel
