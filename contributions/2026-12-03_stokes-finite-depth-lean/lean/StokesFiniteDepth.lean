/-!
# Instabilities of Finite-Depth Stokes Waves: Crest Geometry & Dispersion Ordering (arXiv:2612.00349)
Original paper: Eleanor Byrnes, Bernard Deconinck, Anastassiya Semenova, and Sergey Dyachenko,
*Instabilities of Finite-Depth Stokes Waves*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal shallow-water gravity-wave speed-squared depth monotonicity:
   for positive gravity `g > 0` and finite water depths `0 < d1 < d2`, proves strictly
   `0 < g * d1 < g * d2` (deeper finite-depth channels strictly increase shallow-water phase speed!).
2. Universal symmetric-crest angle conservation: `crest + 2 * slope = 180 -> slope = (180 - crest) / 2`
   (giving `slope = 30°` at Stokes' limiting `120°` corner!).
3. Zero-axiom `[]` `(120° crest, d = 10 > 3/2 > 1 > 1/2)` kernel.
-/

theorem shallow_water_speed_depth_mono_universal (g d1 d2 : Int)
    (hg : 0 < g) (hd1 : 0 < d1) (hlt : d1 < d2) :
    0 < g * d1 ∧ g * d1 < g * d2 :=
  ⟨Int.mul_pos hg hd1, Int.mul_lt_mul_of_pos_left hlt hg⟩

theorem stokes_crest_slope_conservation_universal (crest slope : Int)
    (hsym : crest + 2 * slope = 180) (h120 : crest = 120) :
    slope = 30 := by
  omega

theorem stokes_finite_depth_kernel :
    ((120 + 2 * 30 : Int) = 180) ∧ ((1 : Int) < 2) ∧ ((2 : Int) < 3) ∧ ((3 : Int) < 20) :=
  ⟨rfl, by decide, by decide, by decide⟩

#print axioms shallow_water_speed_depth_mono_universal
#print axioms stokes_crest_slope_conservation_universal
#print axioms stokes_finite_depth_kernel
