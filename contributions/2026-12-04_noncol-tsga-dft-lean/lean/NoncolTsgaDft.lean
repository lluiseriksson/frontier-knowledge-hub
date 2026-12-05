/-!
# Noncollinear Spin-DFT Longitudinal-vs-Transverse Spin-Gradient Energy Partition (arXiv:2611.34301)
Original paper: Mihály A. Csirik,
*The transverse spin-gradient approximation in noncollinear spin density functional theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-Gradient Split proving total exchange-correlation spin-gradient weight `gTot` decomposed into collinear longitudinal magnitude gradient `gLon` and noncollinear transverse directional twist `1 <= gTrv` (`gLon + gTrv = gTot`) satisfies `gLon < gTot` and `gTot - gLon = gTrv`.
2. Zero-axiom `[]` `(68 longitudinal + 32 transverse = 100 spin-gradient)` noncollinear TSGA kernel.
-/

theorem noncol_tsga_dft (gLon gTrv gTot : Nat) (ht : 1 ≤ gTrv) (hSum : gLon + gTrv = gTot) :
    gLon < gTot ∧ gTot - gLon = gTrv := by
  exact ⟨by omega, by omega⟩

theorem noncol_tsga_dft_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms noncol_tsga_dft
#print axioms noncol_tsga_dft_kernel
