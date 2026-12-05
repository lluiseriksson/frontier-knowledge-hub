/-!
# JADES z > 9 Primeval-Galaxy Cosmological UV-to-NIR Wavelength Stretching (arXiv:2612.06269)
Original paper: James A. A. Trussler, Daniel J. Eisenstein, William M. Baker, Andrew J. Bunker et al.,
*The blueprint of primeval galaxy assembly: strong UV line boosts tracing hard radiation fields unveiled in $z > 9$ JADES NIRCam galaxies*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cosmic-Dawn Redshift Stretch proving for any `z >= 9` galaxy (`10 <= zp1`) and positive rest-frame UV wavelength `1 <= lRest`, observed NIRCam wavelength `zp1 * lRest` is at least tenfold stretched (`10 * lRest <= zp1 * lRest`) and strictly redshifted (`lRest < zp1 * lRest`).
2. Zero-axiom `[]` `(z = 9 -> 10 * 1216 = 12160 A)` JADES z>9 kernel.
-/

theorem jades_z9_uv (zp1 lRest : Nat) (hZ : 10 ≤ zp1) (hL : 1 ≤ lRest) :
    10 * lRest ≤ zp1 * lRest ∧ lRest < zp1 * lRest := by
  have h10 : 10 * lRest ≤ zp1 * lRest := Nat.mul_le_mul_right lRest hZ
  exact ⟨h10, by omega⟩

theorem jades_z9_uv_kernel :
    10 * 1216 ≤ 10 * 1216 ∧ 1216 < 10 * 1216 := by
  exact ⟨by decide, by decide⟩

#print axioms jades_z9_uv
#print axioms jades_z9_uv_kernel
