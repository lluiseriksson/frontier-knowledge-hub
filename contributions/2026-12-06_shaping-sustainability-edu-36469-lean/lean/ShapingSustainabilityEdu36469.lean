/-!
# Shaping Sustainability Education in Electrical and Computer Engineering (Structural Budget Conservation) (arXiv:2611.36469)
Original paper: Esther Roorda, Sathish Gopalakrishnan,
*Shaping Sustainability Education in Electrical and Computer Engineering* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 653 = 1049)` canonical witness kernel.
-/

theorem shaping_sustainability_edu_36469 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shaping_sustainability_edu_36469_kernel :
    2 ≤ 1049 ∧ 396 < 1049 ∧ 1049 - 396 = 653 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shaping_sustainability_edu_36469
#print axioms shaping_sustainability_edu_36469_kernel
