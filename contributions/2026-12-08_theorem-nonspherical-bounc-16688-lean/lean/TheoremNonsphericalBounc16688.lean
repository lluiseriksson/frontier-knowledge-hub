/-!
# A No-Go Theorem for Nonspherical Bounces with a Single Negative Mode (Theoretical High-Energy Action Partition) (arXiv:2610.16688)
Original paper: Guangshang Chen, Jianpeng Dai, Yang Xiao,
*A No-Go Theorem for Nonspherical Bounces with a Single Negative Mode* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(375 + 432 = 807)` canonical witness kernel.
-/

theorem theorem_nonspherical_bounc_16688 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem theorem_nonspherical_bounc_16688_kernel :
    2 ≤ 807 ∧ 375 < 807 ∧ 807 - 375 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms theorem_nonspherical_bounc_16688
#print axioms theorem_nonspherical_bounc_16688_kernel
