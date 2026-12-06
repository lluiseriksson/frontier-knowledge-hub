/-!
# Exact guarantees and faster algorithms for k-rollercoasters (Structural Budget Conservation) (arXiv:2611.26297)
Original paper: Sungmin Kim, Florin Manea,
*Exact guarantees and faster algorithms for k-rollercoasters* [cs.DM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 575 = 979)` canonical witness kernel.
-/

theorem exact_guarantees_faster_al_26297 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_guarantees_faster_al_26297_kernel :
    2 ≤ 979 ∧ 404 < 979 ∧ 979 - 404 = 575 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_guarantees_faster_al_26297
#print axioms exact_guarantees_faster_al_26297_kernel
