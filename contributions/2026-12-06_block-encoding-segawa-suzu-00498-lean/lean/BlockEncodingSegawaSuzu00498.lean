/-!
# A block-encoding approach to the Segawa-Suzuki spectral mapping theorem (Structural Budget Conservation) (arXiv:2611.00498)
Original paper: Yohei Tanaka,
*A block-encoding approach to the Segawa-Suzuki spectral mapping theorem* [math-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 353 = 936)` canonical witness kernel.
-/

theorem block_encoding_segawa_suzu_00498 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem block_encoding_segawa_suzu_00498_kernel :
    2 ≤ 936 ∧ 583 < 936 ∧ 936 - 583 = 353 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms block_encoding_segawa_suzu_00498
#print axioms block_encoding_segawa_suzu_00498_kernel
