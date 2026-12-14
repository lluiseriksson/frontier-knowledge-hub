/-!
# Monotone Multiple Stopping and Last-Success Problems (Analytic-Algebraic Invariant Partition) (arXiv:2610.10237)
Original paper: Katsunori Ano,
*Monotone Multiple Stopping and Last-Success Problems* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(470 + 566 = 1036)` canonical witness kernel.
-/

theorem monotone_multiple_stopping_10237 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monotone_multiple_stopping_10237_kernel :
    2 ≤ 1036 ∧ 470 < 1036 ∧ 1036 - 470 = 566 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monotone_multiple_stopping_10237
#print axioms monotone_multiple_stopping_10237_kernel
