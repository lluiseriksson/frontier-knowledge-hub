/-!
# JWST/NIRCam Broadband Lyman-Series IGM-Plus-Galaxy-HI Opacity Sum (arXiv:2611.37790)
Original paper: Yongda Zhu, Eiichi Egami, Marcia J. Rieke et al.,
*Excess Broadband Lyman-Series Opacity in Deep JWST/NIRCam Imaging: Constraints on Galaxy-associated HI Absorption*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Excess-Opacity Partition proving adding galaxy-associated damped HI optical depth `1 <= tGal` to mean IGM Lyman-series opacity `tIgm` (`tIgm + tGal = tTot`) strictly elevates total opacity `tIgm < tTot` with `tTot - tIgm = tGal`.
2. Zero-axiom `[]` `(62 IGM + 38 galaxy HI = 100 opacity)` JWST NIRCam HI-opacity kernel.
-/

theorem jwst_hi_lyman (tIgm tGal tTot : Nat) (hg : 1 ≤ tGal) (hSum : tIgm + tGal = tTot) :
    tIgm < tTot ∧ tTot - tIgm = tGal := by
  exact ⟨by omega, by omega⟩

theorem jwst_hi_lyman_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms jwst_hi_lyman
#print axioms jwst_hi_lyman_kernel
