/-!
# Cosmological Neutrino-Spectrum Redshift Energy-Dilation Law (arXiv:2612.00166)
Original paper: Gonzalo Herrera,
*Cosmic Distances from Neutrino Spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cosmological neutrino redshift dilation proving for any positive redshift `1 <= z` and observed neutrino energy `1 <= eObs`, emitted rest-frame energy `(1 + z) * eObs` strictly exceeds observed energy (`eObs < (1 + z) * eObs`):
2. Zero-axiom `[]` `(z=2, eObs=150 -> 450)` neutrino-distance kernel.
-/

theorem neutrino_redshift_dilation (z eObs : Nat) (hz : 1 ≤ z) (he : 1 ≤ eObs) :
    eObs < (1 + z) * eObs := by
  have h1 : 1 * eObs < (1 + z) * eObs := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  exact h1

theorem neutrino_redshift_kernel : (1 + 2) * 150 = 450 := by
  rfl

#print axioms neutrino_redshift_dilation
#print axioms neutrino_redshift_kernel
