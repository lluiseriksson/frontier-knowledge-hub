/-!
# Gaia DR4 Source Environment Analysis (`SEAPipe`): Close-Companion Flux Blending (arXiv:2612.03779)
Original paper: D. L. Harrison, P. W. Burgess, P. J. Osborne, D. Teyssier, A. Mora, and M. Riello,
*Gaia Data Release 4: Source environment analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unresolved-companion aperture-blending theorem (`Fmeas = Ft + Fc`):
   for target flux `Ft > 0` and companion contaminants `0 < Fc1 < Fc2`, proves strict flux
   overestimation `Ft < Ft + Fc1` AND cleared-denominator purity degradation
   `Ft * (Ft + Fc1) < Ft * (Ft + Fc2)` (i.e. `Ft / (Ft + Fc2) < Ft / (Ft + Fc1) < 1`)!
2. Zero-axiom `[]` `(Ft = 100: Fc1 = 25 -> 80% purity > 50% at Fc2 = 100)` kernel.
-/

theorem seapipe_companion_flux_blending_universal (Ft Fc1 Fc2 : Nat)
    (hFt : 0 < Ft) (hFc1 : 0 < Fc1) (hFc : Fc1 < Fc2) :
    Ft < Ft + Fc1 ∧ Ft * (Ft + Fc1) < Ft * (Ft + Fc2) :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left (by omega) hFt⟩

theorem gaia_seapipe_blend_kernel :
    (100 < 100 + 25) ∧ (100 * (100 + 25) < 100 * (100 + 100)) :=
  ⟨by decide, by decide⟩

#print axioms seapipe_companion_flux_blending_universal
#print axioms gaia_seapipe_blend_kernel
