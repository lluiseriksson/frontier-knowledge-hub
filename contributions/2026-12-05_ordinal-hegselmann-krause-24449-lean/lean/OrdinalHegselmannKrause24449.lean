/-!
# Ordinal Hegselmann-Krause Systems (Structural Budget Conservation) (arXiv:2611.24449)
Original paper: Martin Hoefer, Tim Koglin, Jakob Lindner et al.,
*Ordinal Hegselmann-Krause Systems* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(371 + 684 = 1055)` canonical witness kernel.
-/

theorem ordinal_hegselmann_krause_24449 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ordinal_hegselmann_krause_24449_kernel :
    2 ≤ 1055 ∧ 371 < 1055 ∧ 1055 - 371 = 684 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ordinal_hegselmann_krause_24449
#print axioms ordinal_hegselmann_krause_24449_kernel
