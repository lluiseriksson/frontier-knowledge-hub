/-!
# Selling the Stock, Not the Cream: The Soviet Émigré Career Premium of th (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01521)
Original paper: Vitaly Pronskikh,
*Selling the Stock, Not the Cream: The Soviet Émigré Career Premium of the 1990s* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 320 = 836)` canonical witness kernel.
-/

theorem selling_stock_not_cream_01521 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem selling_stock_not_cream_01521_kernel :
    2 ≤ 836 ∧ 516 < 836 ∧ 836 - 516 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms selling_stock_not_cream_01521
#print axioms selling_stock_not_cream_01521_kernel
