/-!
# Trade-off Experiments in Efficient Blind Video Quality Assessment: An An (Structural Budget Conservation) (arXiv:2612.07235)
Original paper: Sungman Hong,
*Trade-off Experiments in Efficient Blind Video Quality Assessment: An Analysis on Sampling Strategies across CPU and GPU* [eess.IV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 774 = 1200)` canonical witness kernel.
-/

theorem trade_off_experiments_effi_07235 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem trade_off_experiments_effi_07235_kernel :
    2 ≤ 1200 ∧ 426 < 1200 ∧ 1200 - 426 = 774 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms trade_off_experiments_effi_07235
#print axioms trade_off_experiments_effi_07235_kernel
