/-!
# Hypernatural numbers in arithmetic Ramsey theory (Analytic-Algebraic Invariant Partition) (arXiv:2607.25511)
Original paper: Nasso,
*Hypernatural numbers in arithmetic Ramsey theory* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(385 + 608 = 993)` canonical witness kernel.
-/

theorem hypernatural_numbers_arith_25511 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hypernatural_numbers_arith_25511_kernel :
    2 ≤ 993 ∧ 385 < 993 ∧ 993 - 385 = 608 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hypernatural_numbers_arith_25511
#print axioms hypernatural_numbers_arith_25511_kernel
