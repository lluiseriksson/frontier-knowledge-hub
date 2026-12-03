/-!
# Two-Station Sub-Minute Optical Burst Search: Satellite Parallax Discrimination (arXiv:2612.04041)
Original paper: G. Megias Homar, W. J. Marshall, H. Corbett, S. R. Kulkarni, N. M. Law, and M. M. Kasliwal,
*A Two-Station Search for Extragalactic Sub-Minute Optical Bursts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-station geometric parallax separation theorem (`θ = B / d`):
   for positive inter-station baseline `B > 0` and satellite vs extragalactic distances `0 < dSat < dAstro`,
   proves cleared-denominator strict parallax separation `B * dSat < B * dAstro` (`θ_astro < θ_sat`)!
2. Zero-axiom `[]` `(B = 100 km, dLEO = 1000 km < dGEO = 36000 km -> 36× larger LEO parallax)` kernel.
-/

theorem two_station_satellite_parallax_discrimination_universal (B dSat dAstro : Nat)
    (hB : 0 < B) (_hdS : 0 < dSat) (hdist : dSat < dAstro) :
    B * dSat < B * dAstro :=
  Nat.mul_lt_mul_of_pos_left hdist hB

theorem twostation_smob_par_kernel :
    (100 * 1000 < 100 * 36000) ∧ (36000 / 1000 = 36) :=
  ⟨by decide, rfl⟩

#print axioms two_station_satellite_parallax_discrimination_universal
#print axioms twostation_smob_par_kernel
