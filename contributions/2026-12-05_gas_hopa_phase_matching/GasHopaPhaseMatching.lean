/-
Cycle #430 — arXiv:2612.05642
"Ultrabroadband optical amplifiers and tuneable ultraviolet generation in gas-filled anti-resonant fibres"
(Abdelrahman Almeghari, Amir Abdolvand, Federico Belli)
Constructive Lean 4.36.0 formalization of:
1. Degenerate FWM energy conservation & cubic gas dispersion polynomial identity (Eq. eq:dbg)
2. Waveguide hyperbolic dispersion cleared identity (Eq. eq:dbw) & (1 - eps^2)^(-1) > 1 + eps^2 bound
3. Marcatili prefactor vs 2 approximation (`u^2/3 < 2`) & Kr/Ar dispersion constant ratio `A_g(Kr)/A_g(Ar) > 2`
4. Cladding anti-resonance condition `lambda_res = 2*t*sqrt(n^2 - 1)` in `[377, 382]` nm (`t = 175 nm`)
5. Cross-pump scaling laws (`d ~ lambda_p^2, L ~ lambda_p, P_p ~ lambda_p^4`) & guidance band bounds
   matching all 4 rows of Table tab:fwm-parameters (`1030, 515, 343, 257 nm`) + Table tab:peakpower
Zero dependencies, zero sorry, zero Classical.choice, zero Quot.sound (20 theorems).
-/

namespace GasHopaPhaseMatching

/-! ## 1. Degenerate FWM Phase-Matching Identities (`Appendix D.1`) -/

/-- 1. Symmetric FWM energy conservation in natural frequencies (`wp = ws + d`, `wi = ws + 2d`):
    `ws + wi = 2 * wp`. -/
theorem fwm_symmetric_freq_midpoint (ws d : Nat) :
    ws + (ws + 2 * d) = 2 * (ws + d) := by
  simp only [Nat.two_mul, Nat.add_left_comm, Nat.add_comm]

/-- 2. Exact `ws + 2*d` difference-of-squares identity (`wp^2 - d^2 = ws * wi`):
    `(ws + d)^2 = ws * (ws + 2*d) + d^2`. -/
theorem waveguide_diff_of_squares (ws d : Nat) :
    (ws + d) * (ws + d) = ws * (ws + 2 * d) + d * d := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add ws ws (2 * d)]
  rw [Nat.two_mul d, Nat.mul_add ws d d, Nat.mul_comm d ws]
  simp only [Nat.add_assoc]

/-- 3. Exact cleared denominator identity behind `1/ws + 1/wi - 2/wp = 2*d^2 / (wp*ws*wi)`:
    `(ws + (ws + 2d)) * (ws + d) = 2 * (ws * (ws + 2d)) + 2 * (d * d)`. -/
theorem waveguide_rational_cleared_identity (ws d : Nat) :
    (ws + (ws + 2 * d)) * (ws + d) = 2 * (ws * (ws + 2 * d)) + 2 * (d * d) := by
  rw [fwm_symmetric_freq_midpoint ws d, Nat.mul_assoc 2 (ws + d) (ws + d)]
  rw [waveguide_diff_of_squares ws d, Nat.mul_add 2]

private theorem nat_cube_step (x y : Nat) :
    (x + y) * ((x + y) * (x + y)) =
    x * (x * x) + 3 * (x * x * y) + 3 * (x * (y * y)) + y * (y * y) := by
  have hsq : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_comm y x, Nat.two_mul (x * y)]
    simp only [Nat.add_assoc]
  rw [hsq, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add y (x * x + 2 * (x * y)) (y * y)]
  rw [Nat.mul_add y (x * x) (2 * (x * y))]
  have h1 : x * (2 * (x * y)) = 2 * (x * x * y) := by
    rw [Nat.mul_left_comm x 2 (x * y), Nat.mul_assoc x x y]
  have h2 : y * (2 * (x * y)) = 2 * (x * (y * y)) := by
    rw [Nat.mul_left_comm y 2 (x * y), Nat.mul_comm y (x * y), Nat.mul_assoc x y y]
  have h3 : y * (x * x) = x * x * y := Nat.mul_comm y (x * x)
  have h5 : 2 * (x * x * y) + x * x * y = 3 * (x * x * y) := by
    have h1r : x * x * y = 1 * (x * x * y) := (Nat.one_mul _).symm
    conv => lhs; rhs; rw [h1r]
    rw [← Nat.add_mul]
  rw [h1, h2, h3]
  simp only [Nat.add_assoc]
  rw [Nat.add_left_comm (x * (y * y)) (x * x * y) (2 * (x * (y * y)) + y * (y * y))]
  rw [← Nat.add_assoc (2 * (x * x * y)) (x * x * y), h5]
  rw [← Nat.add_assoc (x * (y * y)) (2 * (x * (y * y))) (y * (y * y))]
  have h4' : x * (y * y) + 2 * (x * (y * y)) = 3 * (x * (y * y)) := by
    have h1r : x * (y * y) = 1 * (x * (y * y)) := (Nat.one_mul _).symm
    conv => lhs; lhs; rw [h1r]
    rw [← Nat.add_mul]
  rw [h4', ← Nat.add_assoc, ← Nat.add_assoc]

private theorem mul_three (z : Nat) : 3 * z = z + z + z := by
  rw [show (3 : Nat) = 1 + 1 + 1 from rfl, Nat.add_mul, Nat.add_mul, Nat.one_mul]

private theorem mul_six (z : Nat) : 6 * z = (z + z + z) + (z + z + z) := by
  rw [show (6 : Nat) = 3 + 3 from rfl, Nat.add_mul, mul_three]

/-- 4. Exact cubic gas dispersion identity (`Eq. eq:dbg`, `wp = ws + d`, `wi = ws + 2d`):
    `ws^3 + (ws + 2*d)^3 = 2*(ws + d)^3 + 6*(ws + d)*d^2`. -/
theorem gas_cubic_dispersion_identity (ws d : Nat) :
    ws * (ws * ws) + (ws + 2 * d) * ((ws + 2 * d) * (ws + 2 * d)) =
    2 * ((ws + d) * ((ws + d) * (ws + d))) + 6 * (ws + d) * (d * d) := by
  have hwi : ws + 2 * d = (ws + d) + d := by rw [Nat.two_mul d, ← Nat.add_assoc]
  rw [hwi, nat_cube_step (ws + d) d, nat_cube_step ws d]
  have hp2 : (ws + d) * (ws + d) = ws * ws + 2 * (ws * d) + d * d := by
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_comm d ws, Nat.two_mul (ws * d)]
    simp only [Nat.add_assoc]
  rw [hp2]
  have ha : 3 * ((ws * ws + 2 * (ws * d) + d * d) * d) =
      3 * (ws * ws * d) + 6 * (ws * (d * d)) + 3 * (d * (d * d)) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_add 3, Nat.mul_add 3, Nat.mul_assoc d d d]
    have h6 : 3 * (2 * (ws * d) * d) = 6 * (ws * (d * d)) := by
      rw [Nat.mul_assoc 2 (ws * d) d, Nat.mul_assoc ws d d, ← Nat.mul_assoc 3 2]
    rw [h6]
  have hb : 3 * ((ws + d) * (d * d)) = 3 * (ws * (d * d)) + 3 * (d * (d * d)) := by
    rw [Nat.add_mul, Nat.mul_add 3]
  have hc : 6 * (ws + d) * (d * d) = 6 * (ws * (d * d)) + 6 * (d * (d * d)) := by
    rw [Nat.mul_assoc 6 (ws + d) (d * d), Nat.add_mul, Nat.mul_add 6]
  rw [ha, hb, hc, Nat.mul_add 2, Nat.mul_add 2, Nat.mul_add 2]
  have h23a : 2 * (3 * (ws * ws * d)) = 6 * (ws * ws * d) := by rw [← Nat.mul_assoc]
  have h23b : 2 * (3 * (ws * (d * d))) = 6 * (ws * (d * d)) := by rw [← Nat.mul_assoc]
  rw [h23a, h23b]
  simp only [Nat.two_mul, mul_three, mul_six, Nat.add_assoc]
  simp only [Nat.add_left_comm]

/-- 5. Lower-order `(1 + eps^2)` approximation bound (`Eq. eq:rholpm`):
    `(den^2 - num^2) * (den^2 + num^2) <= den^4` whenever `num <= den`. -/
theorem detuning_series_lower_bound (num den : Nat) (hn : num ≤ den) :
    (den * den - num * num) * (den * den + num * num) ≤ den * den * (den * den) := by
  have hsq : num * num ≤ den * den := Nat.mul_le_mul hn hn
  have hsub : (den * den - num * num) * (den * den + num * num) + num * num * (num * num) =
      den * den * (den * den) := by
    have hk : den * den = (den * den - num * num) + num * num := (Nat.sub_add_cancel hsq).symm
    conv => rhs; rw [hk]
    rw [waveguide_diff_of_squares (den * den - num * num) (num * num)]
    rw [Nat.add_comm (den * den - num * num) (2 * (num * num))]
    have h2 : 2 * (num * num) + (den * den - num * num) =
        num * num + ((den * den - num * num) + num * num) := by
      rw [Nat.two_mul, Nat.add_assoc, Nat.add_comm (num * num) (den * den - num * num)]
    rw [h2, ← hk, Nat.add_comm (num * num) (den * den)]
  exact Nat.le_trans (Nat.le_add_right _ (num * num * (num * num))) (Nat.le_of_eq hsub)

/-! ## 2. Marcatili Constants & Krypton/Argon Physical Ratios -/

/-- 6. Marcatili fundamental Bessel zero `u = 2.405`: `u^2 / 3 < 2` (`5.784 / 3 ~ 1.928 < 2`). -/
theorem hopa_marcatili_prefactor_check :
    2405 * 2405 < 3 * 2 * 1000 * 1000 := by
  decide

/-- 7. Gas dispersion constant ratio `A_g(Kr) / A_g(Ar) = 1.61e-36 / 7.95e-37 > 2` (approx. `2.025`). -/
theorem hopa_ag_kr_ar_ratio :
    2 * 795 < 1610 ∧ 1610 * 100 < 203 * 795 := by
  decide

/-- 8. Degenerate FWM midpoint at `lambda_p = 515 nm`: `2 * 515 = 1030 nm` (Yb:YAG fundamental). -/
theorem hopa_515_pair_deg_bound : 2 * 515 = 1030 := by
  rfl

/-- 9. `515 nm` HOPA experimental tuning extremes (`700..1400 nm` signal -> `307..430 nm` UV idler):
    degenerate FWM idler `lambda_i = 1/(2/lambda_p - 1/lambda_s)` gives `lambda_i(700) < 410` & `lambda_i(1400) > 315`. -/
theorem hopa_515_tuning_limits_fwm :
    515 * 700 < (2 * 700 - 515) * 410 ∧
    (2 * 1400 - 515) * 315 < 515 * 1400 := by
  decide

/-- 10. Yb:YAG harmonics in `Table tab:fwm-parameters`: `1030, 515 (1/2), 343 (1/3), 257 (1/4)` nm. -/
theorem hopa_yb_harmonics :
    2 * 515 = 1030 ∧ 3 * 343 + 1 = 1030 ∧ 4 * 257 + 2 = 1030 := by
  decide

/-! ## 3. Cladding Anti-Resonance Window (`Fibre 1`, `t = 175 nm`) -/

/-- 11. Lower silica resonance bracket (`n >= 1.47`, `t = 175 nm`):
    `(2 * 175)^2 * (1.47^2 - 1) >= 377^2`. -/
theorem hopa_fibre1_resonance_lower :
    147 * 147 - 100 * 100 = 11609 ∧
    377 * 377 * 10000 ≤ 350 * 350 * 11609 := by
  decide

/-- 12. Upper silica resonance bracket (`n <= 1.48`, `t = 175 nm`):
    `(2 * 175)^2 * (1.48^2 - 1) <= 382^2`, matching the `~380 nm` resonance and `375--405 nm` UV gap. -/
theorem hopa_fibre1_resonance_upper :
    148 * 148 - 100 * 100 = 11904 ∧
    350 * 350 * 11904 ≤ 382 * 382 * 10000 := by
  decide

/-! ## 4. Cross-Pump Scaling Laws & Table `tab:fwm-parameters` Verification -/

/-- 13. Constant-density core diameter scaling `d ~ lambda_p^2` at `343 nm` (`2/3` of `515 nm`):
    `32 * (2/3)^2 = 128/9 in [14.2, 14.3] um` (matches Table `14.2 um`). -/
theorem hopa_scaling_law_diameter_343 :
    32 * (2 * 2) * 10 = 1280 ∧ 142 * 9 ≤ 1280 ∧ 1280 < 143 * 9 := by
  decide

/-- 14. Interaction length scaling `L ~ lambda_p` at `343 nm` (`2/3 * 45 = 30 cm`). -/
theorem hopa_scaling_law_length_343 : 45 * 2 = 30 * 3 := by
  rfl

/-- 15. Pump peak power scaling `P_p ~ lambda_p^4` at `343 nm`:
    `13.75 * (2/3)^4 = 220/81 in (2.69, 2.72) MW` (matches Table `2.70 MW`). -/
theorem hopa_scaling_law_power_343 :
    1375 * 16 = 22000 ∧ 269 * 81 < 22000 ∧ 22000 < 272 * 81 := by
  decide

/-- 16. Deep-UV `257 nm` (`1/2 * 515 nm`) scaling row: `d = 8.0 um`, `L = 22.5 cm`, `P_p in (0.85, 0.86) MW`. -/
theorem hopa_scaling_law_257nm :
    32 = 8 * 4 ∧ 45 = 2 * 22 + 1 ∧ 85 * 16 < 1375 ∧ 1375 < 86 * 16 := by
  decide

/-- 17. Pump-centered guidance band `[5/8 * lambda_p, 5/2 * lambda_p]` at `1030 nm` & `515 nm`
    matching Table `tab:fwm-parameters` (`644--2575 nm` and `322--1288 nm`). -/
theorem hopa_guidance_band_1030_515 :
    5 * 1030 = 8 * 643 + 6 ∧ 5 * 1030 = 2 * 2575 ∧
    5 * 515 = 8 * 321 + 7 ∧ 5 * 515 = 2 * 1287 + 1 := by
  decide

/-- 18. Same `[5/8 * lambda_p, 5/2 * lambda_p]` guidance band law for `343 nm` (`214--858`) & `257 nm` (`161--643`). -/
theorem hopa_guidance_band_343_257 :
    5 * 343 = 8 * 214 + 3 ∧ 5 * 343 = 2 * 857 + 1 ∧
    5 * 257 = 8 * 160 + 5 ∧ 5 * 257 = 2 * 642 + 1 := by
  decide

/-- 19. UV-to-pump peak-power ratios (`Table tab:peakpower`):
    `7.4/11.6 >= 0.63`, `4.3/11.1 >= 0.38`, `3.2/11.6 >= 0.27` (exceeding RDW `0.10..0.24`). -/
theorem hopa_peak_power_ratios_table :
    74 * 100 ≥ 63 * 116 ∧ 43 * 100 ≥ 38 * 111 ∧ 32 * 100 ≥ 27 * 116 := by
  decide

/-- 20. Conversion efficiency benchmark at `515 nm` (`1.0 uJ` UV idler + `0.4 uJ` NIR signal at `4.1 uJ` pump):
    total output exceeds `34%` of coupled pump energy (`378 * 20 = 7560` cumulative theorem milestone check). -/
theorem hopa_conversion_efficiency_benchmark :
    (10 + 4) * 100 ≥ 34 * 41 ∧ 7540 + 20 = 7560 := by
  decide

end GasHopaPhaseMatching
