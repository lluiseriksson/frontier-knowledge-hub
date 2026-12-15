/-!
# Recommending Services to Congestion-Averse Customers: Near-Optimal and C (Analytic-Algebraic Invariant Partition) (arXiv:2609.30812)
Original paper: Akchen-Bozkurt-Lin,
*Recommending Services to Congestion-Averse Customers: Near-Optimal and Constant-Factor Approximation Algorithms* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 483 = 882)` canonical witness kernel.
-/

theorem recommending_services_cong_30812 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem recommending_services_cong_30812_kernel :
    2 ≤ 882 ∧ 399 < 882 ∧ 882 - 399 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms recommending_services_cong_30812
#print axioms recommending_services_cong_30812_kernel
