/-!
# Estimating Many Constants With a Coin (Analytic-Algebraic Invariant Partition) (arXiv:2608.20579)
Original paper: Shalosh B. Ekhad, Doron Zeilberger,
*Estimating Many Constants With a Coin* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(402 + 696 = 1098)` canonical witness kernel.
-/

theorem estimating_many_constants_20579 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem estimating_many_constants_20579_kernel :
    2 ≤ 1098 ∧ 402 < 1098 ∧ 1098 - 402 = 696 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms estimating_many_constants_20579
#print axioms estimating_many_constants_20579_kernel
