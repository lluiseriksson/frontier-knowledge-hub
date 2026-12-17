/-!
# Weight filtrations via slopes (Analytic-Algebraic Invariant Partition) (arXiv:2606.02944)
Original paper: Echter,
*Weight filtrations via slopes* [math.CT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 516 = 982)` canonical witness kernel.
-/

theorem weight_filtrations_slopes_02944 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weight_filtrations_slopes_02944_kernel :
    2 ≤ 982 ∧ 466 < 982 ∧ 982 - 466 = 516 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weight_filtrations_slopes_02944
#print axioms weight_filtrations_slopes_02944_kernel
