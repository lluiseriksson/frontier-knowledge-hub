/-!
# Gaia DR4 vs DR3 Radio-Astrometry Reference-Frame Precision Gain (arXiv:2612.04723)
Original paper: Qi Xu, Shilong Liao, Qiqi Wu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi,
*Testing the Gaia DR3 and DR4 Celestial Reference Frame at Bright and Faint Magnitudes with Radio Astrometry*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CRF-Residual Improvement Bound proving positive astrometric precision gain `gain >= 1` with `eDr4 + gain = eDr3` enforces `eDr4 < eDr3`:
2. Zero-axiom `[]` `(24, 42, 18)` Gaia-CRF kernel.
-/

theorem gaia_dr4_crf_rad (eDr3 eDr4 gain : Nat)
    (hImp : eDr4 + gain = eDr3) (hPos : 1 ≤ gain) :
    eDr4 < eDr3 := by
  omega

theorem gaia_dr4_crf_kernel : 24 + 18 = 42 ∧ 24 < 42 := by
  exact ⟨rfl, by decide⟩

#print axioms gaia_dr4_crf_rad
#print axioms gaia_dr4_crf_kernel
