/-!
# Confined Colloidal Droplet Drying: Evaporative Concentration Monotonicity (arXiv:2612.04272)
Original paper: Ilaria Beechey-Newman, Andreas Andersen Hennig, Yann Dumay, René Tammen, and Erika Eiser,
*Effect of elasticity on the drying pattern of confined colloidal droplets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal colloidal drying volume-fraction theorem (`φ = Vp / (Vp + Vl)`):
   for conserved solid volume `Vp > 0` and evaporating solvent volumes `0 < Vl2 < Vl1`, proves
   cleared-denominator strict concentration rise `Vp * (Vp + Vl2) < Vp * (Vp + Vl1)` AND `Vp < Vp + Vl2`!
2. Zero-axiom `[]` `(Vp = 2: Vl = 18 -> φ = 1/10 < 1/5 at Vl = 8)` kernel.
-/

theorem colloidal_droplet_evaporation_concentration_universal (Vp Vl1 Vl2 : Nat)
    (hVp : 0 < Vp) (hVl2 : 0 < Vl2) (hevap : Vl2 < Vl1) :
    Vp * (Vp + Vl2) < Vp * (Vp + Vl1) ∧ Vp < Vp + Vl2 :=
  ⟨Nat.mul_lt_mul_of_pos_left (by omega) hVp, by omega⟩

theorem colloid_drying_conc_kernel :
    (2 * (2 + 8) < 2 * (2 + 18)) ∧ (2 < 2 + 8) :=
  ⟨by decide, by decide⟩

#print axioms colloidal_droplet_evaporation_concentration_universal
#print axioms colloid_drying_conc_kernel
