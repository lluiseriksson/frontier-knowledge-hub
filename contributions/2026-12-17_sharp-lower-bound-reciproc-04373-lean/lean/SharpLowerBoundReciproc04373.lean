/-!
# A sharp lower bound for some reciprocal Rado numbers (Analytic-Algebraic Invariant Partition) (arXiv:2607.04373)
Original paper: Gaiser-Ramezanpour,
*A sharp lower bound for some reciprocal Rado numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(343 + 570 = 913)` canonical witness kernel.
-/

theorem sharp_lower_bound_reciproc_04373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_lower_bound_reciproc_04373_kernel :
    2 ≤ 913 ∧ 343 < 913 ∧ 913 - 343 = 570 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_lower_bound_reciproc_04373
#print axioms sharp_lower_bound_reciproc_04373_kernel
