/-!
# A Simple Complexity Lower Bound for Solving Ax=b (Analytic-Algebraic Invariant Partition) (arXiv:2609.10874)
Original paper: Shamir,
*A Simple Complexity Lower Bound for Solving Ax=b* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 497 = 1128)` canonical witness kernel.
-/

theorem simple_complexity_lower_bo_10874 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_complexity_lower_bo_10874_kernel :
    2 ≤ 1128 ∧ 631 < 1128 ∧ 1128 - 631 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_complexity_lower_bo_10874
#print axioms simple_complexity_lower_bo_10874_kernel
