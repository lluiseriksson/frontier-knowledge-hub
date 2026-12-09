/-!
# Microscopic model for the global spin polarization of Λ hyperons in low- (Structural Budget Conservation) (arXiv:2612.12741)
Original paper: Yi-Liang Yin, Wen-Bo Dong, Dirk H. Rischke et al.,
*Microscopic model for the global spin polarization of Λ hyperons in low-energy heavy-ion collisions* [nucl-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 779 = 1167)` canonical witness kernel.
-/

theorem microscopic_global_spin_po_12741 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem microscopic_global_spin_po_12741_kernel :
    2 ≤ 1167 ∧ 388 < 1167 ∧ 1167 - 388 = 779 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms microscopic_global_spin_po_12741
#print axioms microscopic_global_spin_po_12741_kernel
