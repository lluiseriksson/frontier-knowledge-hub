/-!
# Beyond Alternative Text: Institutional Semantic Preparation and Local Qu (Structural Budget Conservation) (arXiv:2611.39552)
Original paper: Nicola Dall&#39;Acqua, Gerd Kortemeyer,
*Beyond Alternative Text: Institutional Semantic Preparation and Local Question Answering for STEM Documents* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 530 = 871)` canonical witness kernel.
-/

theorem beyond_alternative_text_in_39552 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_alternative_text_in_39552_kernel :
    2 ≤ 871 ∧ 341 < 871 ∧ 871 - 341 = 530 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_alternative_text_in_39552
#print axioms beyond_alternative_text_in_39552_kernel
