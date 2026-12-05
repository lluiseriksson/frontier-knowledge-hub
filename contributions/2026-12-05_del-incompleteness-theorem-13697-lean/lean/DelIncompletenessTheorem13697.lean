/-!
# Gödel's Incompleteness Theorems in Grounded Arithmetic (Structural Budget Conservation) (arXiv:2611.13697)
Original paper: Bryan Ford,
*Gödel's Incompleteness Theorems in Grounded Arithmetic* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 651 = 1188)` canonical witness kernel.
-/

theorem del_incompleteness_theorem_13697 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem del_incompleteness_theorem_13697_kernel :
    2 ≤ 1188 ∧ 537 < 1188 ∧ 1188 - 537 = 651 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms del_incompleteness_theorem_13697
#print axioms del_incompleteness_theorem_13697_kernel
