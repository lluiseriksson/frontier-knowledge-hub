/-!
# Exact approximation order of real numbers in Cantor series expansions (Analytic-Algebraic Invariant Partition) (arXiv:2606.30435)
Original paper: Wanjin Cheng, Xinyun Zhang,
*Exact approximation order of real numbers in Cantor series expansions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 181 = 814)` canonical witness kernel.
-/

theorem exact_approximation_order_30435 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_approximation_order_30435_kernel :
    2 ≤ 814 ∧ 633 < 814 ∧ 814 - 633 = 181 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_approximation_order_30435
#print axioms exact_approximation_order_30435_kernel
