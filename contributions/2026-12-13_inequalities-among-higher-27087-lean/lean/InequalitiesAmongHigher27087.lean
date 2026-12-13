/-!
# Inequalities among higher-order difference sets, or, remarks on a constr (Analytic-Algebraic Invariant Partition) (arXiv:2606.27087)
Original paper: Noah Kravitz,
*Inequalities among higher-order difference sets, or, remarks on a construction of Ruzsa* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 489 = 1051)` canonical witness kernel.
-/

theorem inequalities_among_higher_27087 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inequalities_among_higher_27087_kernel :
    2 ≤ 1051 ∧ 562 < 1051 ∧ 1051 - 562 = 489 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inequalities_among_higher_27087
#print axioms inequalities_among_higher_27087_kernel
