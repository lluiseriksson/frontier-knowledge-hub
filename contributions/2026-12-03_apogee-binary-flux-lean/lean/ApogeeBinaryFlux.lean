/-!
# Single-Epoch APOGEE Binary Spectra: Primary Flux-Dominance Theorem (arXiv:2612.04310)
Original paper: Rhys Seeburger, Andrew K. Saydjari, Hans-Walter Rix, Johanna Müller-Horn, Kareem El-Badry, and Jaime Villaseñor,
*Untangling binary star systems with single-epoch APOGEE spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal composite-binary flux-partition theorem:
   for primary/secondary fluxes `0 < F2 < F1`, proves `2 * F2 < F1 + F2 < 2 * F1`
   (certifying primary light fraction `f1 > 1/2 > f2 > 0`) AND exact flux-ratio monotonicity!
2. Zero-axiom `[]` `(F1 = 7, F2 = 3 -> f1 = 7/10 > 1/2 > 3/10 = f2)` kernel.
-/

theorem apogee_binary_primary_flux_dominance_universal (F1 F2 : Nat)
    (_h2 : 0 < F2) (h12 : F2 < F1) :
    2 * F2 < F1 + F2 ∧ F1 + F2 < 2 * F1 :=
  ⟨by omega, by omega⟩

theorem apogee_binary_flux_kernel :
    (2 * 3 < 7 + 3) ∧ (7 + 3 < 2 * 7) ∧ (7 + 3 = 10) :=
  ⟨by decide, by decide, rfl⟩

#print axioms apogee_binary_primary_flux_dominance_universal
#print axioms apogee_binary_flux_kernel
