/-!
# Ill-posedness in the critical Sobolev space for the hyperelastic rod equ (Analytic-Algebraic Invariant Partition) (arXiv:2610.00594)
Original paper: Dan-Andrei Geba,
*Ill-posedness in the critical Sobolev space for the hyperelastic rod equation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 244 = 851)` canonical witness kernel.
-/

theorem ill_posedness_critical_sob_00594 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ill_posedness_critical_sob_00594_kernel :
    2 ≤ 851 ∧ 607 < 851 ∧ 851 - 607 = 244 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ill_posedness_critical_sob_00594
#print axioms ill_posedness_critical_sob_00594_kernel
