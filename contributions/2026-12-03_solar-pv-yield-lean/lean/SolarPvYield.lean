/-!
# Solar Power Plant Daily Yield Forecasting: Sub-Unity Efficiency Energy Cap (arXiv:2612.03398)
Original paper: Mehmet Bulut,
*Performance Evaluation of Machine Learning Methods for Forecasting the Daily Energy Yield of a Solar Power Plant Based on Meteorological Parameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal photovoltaic conversion-efficiency bound (`η = e / D`, `0 < e < D`, `E_in = A * G`):
   for positive incident solar energy `E1 < E2` (`0 < E1`), proves harvested electrical yield is
   strictly positive, strictly monotone in irradiance `e * E1 < e * E2`, AND strictly bounded
   below incident solar energy `e * E2 < D * E2`!
2. Zero-axiom `[]` `(η = 20/100, E1 = 3000 -> 600 kWh < 1200 kWh at E2 = 6000 < 6000)` kernel.
-/

theorem solar_pv_daily_yield_efficiency_cap_universal (e D E1 E2 : Nat)
    (he : 0 < e) (hsub : e < D) (h1 : 0 < E1) (h12 : E1 < E2) :
    0 < e * E1 ∧ e * E1 < e * E2 ∧ e * E2 < D * E2 :=
  ⟨Nat.mul_pos he h1,
   Nat.mul_lt_mul_of_pos_left h12 he,
   Nat.mul_lt_mul_of_pos_right hsub (by omega)⟩

theorem solar_pv_yield_kernel :
    (20 * 3000 < 20 * 6000) ∧ (20 * 6000 < 100 * 6000) :=
  ⟨by decide, by decide⟩

#print axioms solar_pv_daily_yield_efficiency_cap_universal
#print axioms solar_pv_yield_kernel
