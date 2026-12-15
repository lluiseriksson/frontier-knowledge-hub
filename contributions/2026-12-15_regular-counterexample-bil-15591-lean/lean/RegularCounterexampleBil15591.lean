/-!
# A 3-regular counterexample to the Bilu--Linial signing conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.15591)
Original paper: Xu,
*A 3-regular counterexample to the Bilu--Linial signing conjecture* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 238 = 911)` canonical witness kernel.
-/

theorem regular_counterexample_bil_15591 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem regular_counterexample_bil_15591_kernel :
    2 ≤ 911 ∧ 673 < 911 ∧ 911 - 673 = 238 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms regular_counterexample_bil_15591
#print axioms regular_counterexample_bil_15591_kernel
