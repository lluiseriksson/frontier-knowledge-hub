/-!
# Gaia DR4 Young Stellar Object Variability: Peak-to-Peak Amplitude Nesting (arXiv:2612.03491)
Original paper: Marc Audard, Máté Madarász, Julia Roquette, Máté Szilágyi, Gábor Marton, and Tímea Juhász,
*Gaia Data Release 4: Characterising the variability of young stellar objects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal photometric peak-to-peak variability amplitude theorem (`A = mmax - mmin`):
   for global light-curve extrema `mmin <= m1 <= m2 <= mmax`, proves:
   - Nonnegativity `0 <= mmax - mmin` and exact zero-amplitude equivalence `mmax - mmin = 0 ↔ mmax = mmin`,
   - Sub-baseline amplitude upper bound `m2 - m1 <= mmax - mmin` (longer Gaia DR4 baseline never shrinks peak-to-peak amplitude!)!
2. Zero-axiom `[]` `(mmin = 110, m1 = 115, m2 = 125, mmax = 130 -> sub-amp 10 <= 20 full amp)` kernel.
-/

theorem yso_photometric_amplitude_nesting_universal (mmin m1 m2 mmax : Int)
    (h1 : mmin ≤ m1) (h12 : m1 ≤ m2) (h2 : m2 ≤ mmax) :
    0 ≤ mmax - mmin ∧
    (mmax - mmin = 0 ↔ mmax = mmin) ∧
    m2 - m1 ≤ mmax - mmin :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem gaia_yso_amp_kernel :
    ((125 - 115 : Int) ≤ 130 - 110) ∧ ((130 - 110 : Int) = 20) :=
  ⟨by decide, rfl⟩

#print axioms yso_photometric_amplitude_nesting_universal
#print axioms gaia_yso_amp_kernel
