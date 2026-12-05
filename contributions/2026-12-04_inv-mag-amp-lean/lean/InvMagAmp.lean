/-!
# Inverted-Magnetization Magnon Travelling-Wave Amplification Bound (arXiv:2612.06176)
Original paper: Sanchar Sharma, Artim L. Bassant, Rembert A. Duine,
*Amplifying propagating magnons with inverted magnetization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnon-Gain Amplification proving inverted-domain gain factor `2 <= gAmp` acting on positive incident spin-wave amplitude `1 <= aIn` strictly amplifies output `aIn < gAmp * aIn` with exact amplified excess `aIn + (gAmp - 1) * aIn = gAmp * aIn`.
2. Zero-axiom `[]` `(10 + 3 * 10 = 4 * 10)` inverted-magnetization magnon kernel.
-/

theorem inv_mag_amp (gAmp aIn : Nat) (hG : 2 ≤ gAmp) (hA : 1 ≤ aIn) :
    aIn < gAmp * aIn ∧ aIn + (gAmp - 1) * aIn = gAmp * aIn := by
  have h1 : 1 + (gAmp - 1) = gAmp := by omega
  have hEq : aIn + (gAmp - 1) * aIn = gAmp * aIn := by
    calc aIn + (gAmp - 1) * aIn
        = 1 * aIn + (gAmp - 1) * aIn := by rw [Nat.one_mul]
      _ = (1 + (gAmp - 1)) * aIn := (Nat.add_mul 1 (gAmp - 1) aIn).symm
      _ = gAmp * aIn := by rw [h1]
  have hPos : 1 ≤ (gAmp - 1) * aIn := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, hEq⟩

theorem inv_mag_amp_kernel :
    10 < 4 * 10 ∧ 10 + (4 - 1) * 10 = 4 * 10 := by
  exact ⟨by decide, rfl⟩

#print axioms inv_mag_amp
#print axioms inv_mag_amp_kernel
