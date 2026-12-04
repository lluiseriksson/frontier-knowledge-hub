/-!
# Global Climate Population-Exposure Exact Demographic-Hazard Attribution Identity (arXiv:2612.00522)
Original paper: Peter Waldert, Matthias Berger, Elisabeth Kleint, Lukas Schaffer, David Kneidinger, Tobias Schreck,
*Exploring Global Climate Projections in a Socioeconomic Context through Guided Storytelling and Population Exposure Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exposure-growth decomposition proving `p2*d2 - p1*d1 = (p2 - p1)*d1 + p2*(d2 - d1)` cleanly attributes increased climate person-day exposure into demographic growth plus climate-hazard intensification:
2. Zero-axiom `[]` climate population-exposure kernel.
-/

theorem climate_exposure_attribution (p1 p2 d1 d2 : Int) :
    p2 * d2 - p1 * d1 = (p2 - p1) * d1 + p2 * (d2 - d1) := by
  rw [Int.sub_mul, Int.mul_sub]
  omega

theorem climate_expos_kernel : ((1250 * 20 - 1000 * 12) : Int) = (1250 - 1000) * 12 + 1250 * (20 - 12) := by
  decide

#print axioms climate_exposure_attribution
#print axioms climate_expos_kernel
