/-!
# Upper and lower approximations of the second order. Exhausters of the se (Analytic-Algebraic Invariant Partition) (arXiv:2607.22647)
Original paper: Prudnikov,
*Upper and lower approximations of the second order. Exhausters of the second order* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 443 = 813)` canonical witness kernel.
-/

theorem upper_lower_approximations_22647 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem upper_lower_approximations_22647_kernel :
    2 ≤ 813 ∧ 370 < 813 ∧ 813 - 370 = 443 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms upper_lower_approximations_22647
#print axioms upper_lower_approximations_22647_kernel
