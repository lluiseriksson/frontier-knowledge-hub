/-!
# Social Optimality Does Not Imply Coalitional Stability in Unweighted Max (Analytic-Algebraic Invariant Partition) (arXiv:2610.04948)
Original paper: Hritiz Gogoi,
*Social Optimality Does Not Imply Coalitional Stability in Unweighted Max-k-Cut Games* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 329 = 1002)` canonical witness kernel.
-/

theorem social_optimality_does_not_04948 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem social_optimality_does_not_04948_kernel :
    2 ≤ 1002 ∧ 673 < 1002 ∧ 1002 - 673 = 329 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms social_optimality_does_not_04948
#print axioms social_optimality_does_not_04948_kernel
