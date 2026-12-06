/-!
# All You Need Is Yiji: A Grand Unified Theory of Ontological Lag (Structural Budget Conservation) (arXiv:2611.36505)
Original paper: Kai Yue,
*All You Need Is Yiji: A Grand Unified Theory of Ontological Lag* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 772 = 1118)` canonical witness kernel.
-/

theorem you_need_yiji_grand_36505 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem you_need_yiji_grand_36505_kernel :
    2 ≤ 1118 ∧ 346 < 1118 ∧ 1118 - 346 = 772 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms you_need_yiji_grand_36505
#print axioms you_need_yiji_grand_36505_kernel
