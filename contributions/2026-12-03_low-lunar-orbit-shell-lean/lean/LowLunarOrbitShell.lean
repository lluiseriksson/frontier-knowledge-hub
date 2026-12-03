/-!
# Maintenance-Free Low Lunar Orbit Altitude Shell Coverage (arXiv:2612.03360)
Original paper: Fu-Yuen Hsiao, Kaiti Wang, and Wei-Cheng Chou,
*Sampling a prescribed altitude shell with a maintenance-free low lunar orbit:
inclination, insertion phase and coverage limits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal eccentric-orbit radial shell identity & necessary coverage bound:
   with perilune `r_p = a - c` and apolune `r_a = a + c` (where `c = a * e >= 0`),
   if the orbit covers `[R_lo, R_hi]` (`r_p <= R_lo` and `R_hi <= r_a`), then
   necessarily `2 * c = r_a - r_p >= R_hi - R_lo` and `r_p + r_a = 2 * a`.
2. Universal perilune safety margin under tesseral offset `delta`:
   if `R_M + delta < r_p`, the near-side perilune altitude `r_p - delta - R_M > 0`.
3. Zero-axiom `[]` 50--200 km lunar shell (`a = 1862, c = 75, delta = 35 -> margin = 15 km`) kernel.
-/

theorem eccentric_orbit_shell_coverage_necessary_universal (a c R_lo R_hi : Int)
    (hc : 0 ≤ c) (hlo : a - c ≤ R_lo) (hhi : R_hi ≤ a + c) :
    ((a + c) - (a - c) = 2 * c) ∧
    ((a - c) + (a + c) = 2 * a) ∧
    (0 ≤ 2 * c) ∧
    R_hi - R_lo ≤ 2 * c := by
  exact ⟨by omega, by omega, by omega, by omega⟩

theorem lunar_perilune_tesseral_margin_universal (r_p R_M delta : Int)
    (hsafe : R_M + delta < r_p) :
    0 < r_p - delta - R_M := by
  omega

theorem low_lunar_orbit_shell_kernel :
    ((1862 - 75 - 1737 : Int) = 50) ∧
    ((1862 + 75 - 1737 : Int) = 200) ∧
    ((1862 - 75 - 35 - 1737 : Int) = 15) :=
  ⟨rfl, rfl, rfl⟩

#print axioms eccentric_orbit_shell_coverage_necessary_universal
#print axioms lunar_perilune_tesseral_margin_universal
#print axioms low_lunar_orbit_shell_kernel
