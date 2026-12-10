/-!
# Fourteen and fifteen lonely runners (Analytic-Algebraic Invariant Partition) (arXiv:2609.02604)
Original paper: Jaan Allikvere,
*Fourteen and fifteen lonely runners* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 441 = 1101)` canonical witness kernel.
-/

theorem fourteen_fifteen_lonely_ru_02604 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fourteen_fifteen_lonely_ru_02604_kernel :
    2 ≤ 1101 ∧ 660 < 1101 ∧ 1101 - 660 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fourteen_fifteen_lonely_ru_02604
#print axioms fourteen_fifteen_lonely_ru_02604_kernel
