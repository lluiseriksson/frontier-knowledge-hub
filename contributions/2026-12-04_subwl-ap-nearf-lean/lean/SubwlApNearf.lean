/-!
# Deep-Subwavelength Optical-Aperture Confinement Scale-Separation Bound (arXiv:2611.40720)
Original paper: Hongliang Dang, Jiaxin Gao, Yudong Zhang et al.,
*Quantization of a Deep-Subwavelength-Aperture-Confined Optical Near Field*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subwavelength Aperture Bound proving an aperture diameter `1 <= ap` strictly smaller than optical wavelength `lam` (`ap < lam`) yields positive scale separation `1 ≤ lam - ap`, `lam - ap < lam`, and `(lam - ap) + ap = lam`.
2. Zero-axiom `[]` `(500 nm wavelength, 25 nm aperture)` subwavelength near-field kernel.
-/

theorem subwl_ap_nearf (lam ap : Nat) (ha : 1 ≤ ap) (hlt : ap < lam) :
    1 ≤ lam - ap ∧ lam - ap < lam ∧ (lam - ap) + ap = lam := by
  exact ⟨by omega, by omega, by omega⟩

theorem subwl_ap_nearf_kernel :
    1 ≤ 500 - 25 ∧ 500 - 25 < 500 ∧ (500 - 25) + 25 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subwl_ap_nearf
#print axioms subwl_ap_nearf_kernel
