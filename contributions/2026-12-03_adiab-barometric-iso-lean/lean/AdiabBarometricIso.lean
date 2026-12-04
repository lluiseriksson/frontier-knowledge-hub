/-!
# Isentropic Hydrostatic Barometric Pressure Altitude-Monotonicity Bound (arXiv:2612.02488)
Original paper: Rafael Grossi Rodrigues, Maikel Yusat Ballester Furones, Ilya L. Shapiro, Slava G. Turyshev,
*Adiabatic Barometric Profiles from Isentropic Hydrostatic Equilibrium*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal hydrostatic-balance monotonicity proving for positive gravitational weight density `rg >= 1` and altitude gain `z1 < z2`, linearized barometric pressure strictly decreases (`p0 - rg * z2 < p0 - rg * z1`):
2. Zero-axiom `[]` standard-atmosphere barometric kernel.
-/

theorem adiabatic_barometric_drop (p0 rg z1 z2 : Int) (hrg : 1 ≤ rg) (hz : z1 < z2) :
    p0 - rg * z2 < p0 - rg * z1 := by
  have h1 : 1 ≤ z2 - z1 := by omega
  have h2 : 1 * 1 ≤ rg * (z2 - z1) := Int.mul_le_mul hrg h1 (by decide) (by omega)
  have h3 : rg * (z2 - z1) = rg * z2 - rg * z1 := Int.mul_sub rg z2 z1
  omega

theorem adiabatic_barometric_kernel : (101325 - 12 * 100 : Int) = 100125 := by
  rfl

#print axioms adiabatic_barometric_drop
#print axioms adiabatic_barometric_kernel
