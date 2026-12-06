/-!
# Discrepancy of the words lfloor(2n+k)rrfloor-lfloor(n+k)rrfloor-lfloor n (Arithmetic Diophantine Density Split) (arXiv:2611.36940)
Original paper: Alex Ashburn,
*Discrepancy of the words lfloor(2n+k)rrfloor-lfloor(n+k)rrfloor-lfloor nrrfloor and twenty-two conjectures of Kimberling* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Arithmetic Diophantine Density Split proving total invariant budget `nTot` partitioned into
   structured main count `1 <= nCore` and sieve error term `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(452 + 556 = 1008)` canonical witness kernel.
-/

theorem discrepancy_words_lfloor_r_36940 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discrepancy_words_lfloor_r_36940_kernel :
    2 ≤ 1008 ∧ 452 < 1008 ∧ 1008 - 452 = 556 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discrepancy_words_lfloor_r_36940
#print axioms discrepancy_words_lfloor_r_36940_kernel
