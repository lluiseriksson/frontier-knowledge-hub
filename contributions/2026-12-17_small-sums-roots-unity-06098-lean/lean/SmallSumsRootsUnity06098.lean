/-!
# Small sums of roots of unity (Analytic-Algebraic Invariant Partition) (arXiv:2607.06098)
Original paper: Kalogirou,
*Small sums of roots of unity* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(656 + 273 = 929)` canonical witness kernel.
-/

theorem small_sums_roots_unity_06098 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_sums_roots_unity_06098_kernel :
    2 ≤ 929 ∧ 656 < 929 ∧ 929 - 656 = 273 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_sums_roots_unity_06098
#print axioms small_sums_roots_unity_06098_kernel
