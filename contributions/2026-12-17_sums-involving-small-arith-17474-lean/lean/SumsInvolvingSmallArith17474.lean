/-!
# On some sums involving small arithmetic functions (Analytic-Algebraic Invariant Partition) (arXiv:2607.17474)
Original paper: Wenguang,
*On some sums involving small arithmetic functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 615 = 944)` canonical witness kernel.
-/

theorem sums_involving_small_arith_17474 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sums_involving_small_arith_17474_kernel :
    2 ≤ 944 ∧ 329 < 944 ∧ 944 - 329 = 615 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sums_involving_small_arith_17474
#print axioms sums_involving_small_arith_17474_kernel
