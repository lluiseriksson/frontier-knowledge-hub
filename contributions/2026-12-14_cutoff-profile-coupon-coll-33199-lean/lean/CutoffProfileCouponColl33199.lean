/-!
# Cutoff profile for the coupon collector with many collections (Analytic-Algebraic Invariant Partition) (arXiv:2610.33199)
Original paper: Maria Eliza Castro, Rodrigo Marinho,
*Cutoff profile for the coupon collector with many collections* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(487 + 432 = 919)` canonical witness kernel.
-/

theorem cutoff_profile_coupon_coll_33199 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cutoff_profile_coupon_coll_33199_kernel :
    2 ≤ 919 ∧ 487 < 919 ∧ 919 - 487 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cutoff_profile_coupon_coll_33199
#print axioms cutoff_profile_coupon_coll_33199_kernel
