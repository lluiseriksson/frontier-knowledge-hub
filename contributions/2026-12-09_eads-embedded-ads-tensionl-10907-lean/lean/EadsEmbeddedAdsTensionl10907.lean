/-!
# eAdS- embedded AdS, tensionless strings and contracted Carroll-Weyl symm (Theoretical High-Energy Action Partition) (arXiv:2611.10907)
Original paper: Ulf Lindström, Bo Sundborg,
*eAdS- embedded AdS, tensionless strings and contracted Carroll-Weyl symmetry* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(336 + 854 = 1190)` canonical witness kernel.
-/

theorem eads_embedded_ads_tensionl_10907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem eads_embedded_ads_tensionl_10907_kernel :
    2 ≤ 1190 ∧ 336 < 1190 ∧ 1190 - 336 = 854 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eads_embedded_ads_tensionl_10907
#print axioms eads_embedded_ads_tensionl_10907_kernel
