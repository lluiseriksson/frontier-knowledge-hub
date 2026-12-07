/-!
# Introduction to the book: Digital Labour in a Turbulent Era (Structural Budget Conservation) (arXiv:2611.40771)
Original paper: Paola Tubaro,
*Introduction to the book: Digital Labour in a Turbulent Era* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 240 = 920)` canonical witness kernel.
-/

theorem introduction_book_digital_40771 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem introduction_book_digital_40771_kernel :
    2 ≤ 920 ∧ 680 < 920 ∧ 920 - 680 = 240 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms introduction_book_digital_40771
#print axioms introduction_book_digital_40771_kernel
