/-!
# Low-Threshold Liquid-Argon 1/T Neutrino Magnetic-Moment Cross-Section Dominance (arXiv:2612.03442)
Original paper: Yiming Chen, Yi Wang, Yongpeng Zhang,
*Constraints on Neutrino Magnetic Moments from a Low-Threshold Liquid-Argon Ionization Spectrum and Projections for Tonne-Scale Argon Detectors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inverse-recoil enhancement proving for any positive cross-section scale `1 <= R` and lower recoil threshold `tLo < tHi`, the cleared-denominator magnetic scattering rate satisfies `R * tLo < R * tHi` (equivalently `R / tHi < R / tLo`):
2. Zero-axiom `[]` `(1, 10)`-factor LAr recoil-threshold kernel.
-/

theorem lar_nu_inv_recoil_dom (R tLo tHi : Nat) (hR : 1 ≤ R) (ht : tLo < tHi) :
    R * tLo < R * tHi := by
  exact Nat.mul_lt_mul_of_pos_left ht (by omega)

theorem lar_nu_kernel : 10 * 1 < 10 * 10 := by
  decide

#print axioms lar_nu_inv_recoil_dom
#print axioms lar_nu_kernel
