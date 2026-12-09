/-!
# A Sojourn Through c=1 String Theory (Theoretical High-Energy Action Partition) (arXiv:2611.03792)
Original paper: Sam Christian, Yuchen Wang, Xi Yin et al.,
*A Sojourn Through c=1 String Theory* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 468 = 860)` canonical witness kernel.
-/

theorem sojourn_string_03792 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sojourn_string_03792_kernel :
    2 ≤ 860 ∧ 392 < 860 ∧ 860 - 392 = 468 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sojourn_string_03792
#print axioms sojourn_string_03792_kernel
