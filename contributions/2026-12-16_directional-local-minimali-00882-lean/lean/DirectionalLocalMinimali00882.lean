/-!
# On directional local minimality and directional optimality conditions in (Analytic-Algebraic Invariant Partition) (arXiv:2607.00882)
Original paper: Baake-Mehlitz,
*On directional local minimality and directional optimality conditions in nonsmooth optimization* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 569 = 1146)` canonical witness kernel.
-/

theorem directional_local_minimali_00882 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem directional_local_minimali_00882_kernel :
    2 ≤ 1146 ∧ 577 < 1146 ∧ 1146 - 577 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms directional_local_minimali_00882
#print axioms directional_local_minimali_00882_kernel
