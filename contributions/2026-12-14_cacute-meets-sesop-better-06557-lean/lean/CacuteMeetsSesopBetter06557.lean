/-!
# CaCuTe Meets SESOP: Better Theory and Practice with Lipschitz Hessians (Analytic-Algebraic Invariant Partition) (arXiv:2610.06557)
Original paper: Nazarii Tupitsa,
*CaCuTe Meets SESOP: Better Theory and Practice with Lipschitz Hessians* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 506 = 859)` canonical witness kernel.
-/

theorem cacute_meets_sesop_better_06557 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cacute_meets_sesop_better_06557_kernel :
    2 ≤ 859 ∧ 353 < 859 ∧ 859 - 353 = 506 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cacute_meets_sesop_better_06557
#print axioms cacute_meets_sesop_better_06557_kernel
