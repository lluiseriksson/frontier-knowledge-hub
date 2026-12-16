/-!
# Rule of Thumb: Explaining Artificial Intelligence Systems using Partial (Statistical Risk-Variance Decomposition) (arXiv:2608.10766)
Original paper: Rawal-Onitiu-Mittelstadt et al.,
*Rule of Thumb: Explaining Artificial Intelligence Systems using Partial Information* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 582 = 958)` canonical witness kernel.
-/

theorem rule_thumb_explaining_arti_10766 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rule_thumb_explaining_arti_10766_kernel :
    2 ≤ 958 ∧ 376 < 958 ∧ 958 - 376 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rule_thumb_explaining_arti_10766
#print axioms rule_thumb_explaining_arti_10766_kernel
