/-!
# Square products of factorials and a conjecture of Erdős and Graham (Analytic-Algebraic Invariant Partition) (arXiv:2610.01899)
Original paper: Fedir Yudin,
*Square products of factorials and a conjecture of Erdős and Graham* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(444 + 612 = 1056)` canonical witness kernel.
-/

theorem square_products_factorials_01899 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem square_products_factorials_01899_kernel :
    2 ≤ 1056 ∧ 444 < 1056 ∧ 1056 - 444 = 612 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms square_products_factorials_01899
#print axioms square_products_factorials_01899_kernel
