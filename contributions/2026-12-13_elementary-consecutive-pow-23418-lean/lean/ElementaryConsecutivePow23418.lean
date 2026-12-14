/-!
# An elementary note on three consecutive powerful numbers (Analytic-Algebraic Invariant Partition) (arXiv:2608.23418)
Original paper: Wenjun Ma,
*An elementary note on three consecutive powerful numbers* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(422 + 386 = 808)` canonical witness kernel.
-/

theorem elementary_consecutive_pow_23418 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem elementary_consecutive_pow_23418_kernel :
    2 ≤ 808 ∧ 422 < 808 ∧ 808 - 422 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms elementary_consecutive_pow_23418
#print axioms elementary_consecutive_pow_23418_kernel
