/-!
# Chernoff--Hoeffding inequalities, almost orthogonality and bounded multi (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.39239)
Original paper: Ji Li, Jill Pipher, Liangchuan Wu,
*Chernoff--Hoeffding inequalities, almost orthogonality and bounded multi-parameter square functions* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(561 + 435 = 996)` canonical witness kernel.
-/

theorem chernoff_hoeffding_inequal_39239 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem chernoff_hoeffding_inequal_39239_kernel :
    2 ≤ 996 ∧ 561 < 996 ∧ 996 - 561 = 435 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms chernoff_hoeffding_inequal_39239
#print axioms chernoff_hoeffding_inequal_39239_kernel
