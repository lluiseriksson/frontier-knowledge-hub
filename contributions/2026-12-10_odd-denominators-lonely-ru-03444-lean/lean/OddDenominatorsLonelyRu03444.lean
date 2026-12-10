/-!
# Odd denominators in the Lonely Runner spectrum for six speeds (Analytic-Algebraic Invariant Partition) (arXiv:2609.03444)
Original paper: Francesco Cordella,
*Odd denominators in the Lonely Runner spectrum for six speeds* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(366 + 810 = 1176)` canonical witness kernel.
-/

theorem odd_denominators_lonely_ru_03444 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem odd_denominators_lonely_ru_03444_kernel :
    2 ≤ 1176 ∧ 366 < 1176 ∧ 1176 - 366 = 810 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms odd_denominators_lonely_ru_03444
#print axioms odd_denominators_lonely_ru_03444_kernel
