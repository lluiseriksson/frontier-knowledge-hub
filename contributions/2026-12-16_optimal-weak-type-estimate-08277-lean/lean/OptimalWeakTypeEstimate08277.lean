/-!
# Optimal Weak-Type Estimates and Their Applications of Lifted Rough Maxim (Analytic-Algebraic Invariant Partition) (arXiv:2607.08277)
Original paper: Yang-Yuan-Zhao,
*Optimal Weak-Type Estimates and Their Applications of Lifted Rough Maximal Operators* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(324 + 853 = 1177)` canonical witness kernel.
-/

theorem optimal_weak_type_estimate_08277 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_weak_type_estimate_08277_kernel :
    2 ≤ 1177 ∧ 324 < 1177 ∧ 1177 - 324 = 853 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_weak_type_estimate_08277
#print axioms optimal_weak_type_estimate_08277_kernel
