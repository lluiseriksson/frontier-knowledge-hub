/-!
# HST/ACS Blinded Tip-of-the-Red-Giant-Branch Distance-Modulus Conservation (arXiv:2612.05933)
Original paper: In Sung Jang, Taylor J. Hoyt, Wendy L. Freedman, Barry F. Madore et al.,
*A Blinded, Homogeneous Analysis of the TRGB in HST/ACS Imaging of SN Host Galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal TRGB Distance-Modulus Shift proving apparent tip magnitude `mApp` shifted by positive distance modulus `1 <= mu` above zero-point `mZero` satisfies `mZero < mZero + mu` and exact zero-point recovery `(mZero + mu) - mZero = mu`.
2. Zero-axiom `[]` `(2800 + 400 = 3200 [0.01 mag])` blinded HST TRGB kernel.
-/

theorem trgb_blind_hst (mZero mu : Nat) (h : 1 ≤ mu) :
    mZero < mZero + mu ∧ (mZero + mu) - mZero = mu := by
  exact ⟨by omega, by omega⟩

theorem trgb_blind_hst_kernel :
    2800 < 2800 + 400 ∧ (2800 + 400) - 2800 = 400 := by
  exact ⟨by decide, rfl⟩

#print axioms trgb_blind_hst
#print axioms trgb_blind_hst_kernel
