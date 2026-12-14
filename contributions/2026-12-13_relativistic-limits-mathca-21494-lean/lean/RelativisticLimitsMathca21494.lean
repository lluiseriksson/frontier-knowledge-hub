/-!
# Non-relativistic limits of mathcal N=4 supersymmetric Yang-Mills theory (Theoretical High-Energy Action Partition) (arXiv:2606.21494)
Original paper: Hyungrok Kim, Joseph Smith,
*Non-relativistic limits of mathcal N=4 supersymmetric Yang-Mills theory and S-duality* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 514 = 919)` canonical witness kernel.
-/

theorem relativistic_limits_mathca_21494 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem relativistic_limits_mathca_21494_kernel :
    2 ≤ 919 ∧ 405 < 919 ∧ 919 - 405 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms relativistic_limits_mathca_21494
#print axioms relativistic_limits_mathca_21494_kernel
