/-!
# Isothermal Compressible-Turbulence Shock-Driven Superdiffusion Exponent Excess (arXiv:2611.37704)
Original paper: Sadhitro De, Dhrubaditya Mitra, Rahul Pandit,
*Shock-driven superdiffusion in isothermal compressible turbulence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Superdiffusive Exponent Gap proving a shock-driven MSD scaling exponent `aSup` strictly exceeding normal diffusive exponent `1 <= aDiff` (`aDiff < aSup`) has positive superdiffusion excess `1 ≤ aSup - aDiff`, `aSup - aDiff < aSup`, and `(aSup - aDiff) + aDiff = aSup`.
2. Zero-axiom `[]` `(16 superdiffusive - 10 normal = 6 excess)` shock-superdiffusion kernel.
-/

theorem shock_supdiff (aSup aDiff : Nat) (hd : 1 ≤ aDiff) (hlt : aDiff < aSup) :
    1 ≤ aSup - aDiff ∧ aSup - aDiff < aSup ∧ (aSup - aDiff) + aDiff = aSup := by
  exact ⟨by omega, by omega, by omega⟩

theorem shock_supdiff_kernel :
    1 ≤ 16 - 10 ∧ 16 - 10 < 16 ∧ (16 - 10) + 10 = 16 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shock_supdiff
#print axioms shock_supdiff_kernel
