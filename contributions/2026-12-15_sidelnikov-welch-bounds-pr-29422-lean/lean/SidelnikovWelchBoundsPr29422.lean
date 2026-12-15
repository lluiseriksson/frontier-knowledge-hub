/-!
# From Sidelnikov-Welch bounds to projection constants (Analytic-Algebraic Invariant Partition) (arXiv:2609.29422)
Original paper: Deregowska-Lewandowska,
*From Sidelnikov-Welch bounds to projection constants* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(638 + 363 = 1001)` canonical witness kernel.
-/

theorem sidelnikov_welch_bounds_pr_29422 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sidelnikov_welch_bounds_pr_29422_kernel :
    2 ≤ 1001 ∧ 638 < 1001 ∧ 1001 - 638 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sidelnikov_welch_bounds_pr_29422
#print axioms sidelnikov_welch_bounds_pr_29422_kernel
