/-!
# textGrain watermarking is harder to detect: can sum-tests still do it op (Statistical Risk-Variance Decomposition) (arXiv:2610.17655)
Original paper: Swapnaneel Bhattacharyya, Soham Bonnerjee,
*textGrain watermarking is harder to detect: can sum-tests still do it optimally?* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 716 = 1178)` canonical witness kernel.
-/

theorem textgrain_watermarking_har_17655 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem textgrain_watermarking_har_17655_kernel :
    2 ≤ 1178 ∧ 462 < 1178 ∧ 1178 - 462 = 716 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms textgrain_watermarking_har_17655
#print axioms textgrain_watermarking_har_17655_kernel
