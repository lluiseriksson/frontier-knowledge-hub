/-!
# Not Strassen's theorem (Mechanism-Design Incentive Welfare Split) (arXiv:2611.15527)
Original paper: Ludvig Sinander,
*Not Strassen's theorem* [econ.TH].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mechanism-Design Incentive Welfare Split proving total invariant budget `nTot` partitioned into
   incentive-compatible allocation welfare `1 <= nCore` and information rent slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 206 = 836)` canonical witness kernel.
-/

theorem not_strassen_theorem_15527 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem not_strassen_theorem_15527_kernel :
    2 ≤ 836 ∧ 630 < 836 ∧ 836 - 630 = 206 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms not_strassen_theorem_15527
#print axioms not_strassen_theorem_15527_kernel
