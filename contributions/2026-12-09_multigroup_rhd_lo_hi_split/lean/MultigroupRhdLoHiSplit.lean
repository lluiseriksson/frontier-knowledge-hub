/-
  arXiv:2612.10490 — Multigroup radiation transport and photochemistry in Quokka
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MultigroupRhdLoHiSplit

def totalFourForce (glo ghi : Int) : Int := glo + ghi
def planckResidual (chi radB cE : Int) : Int := chi * radB - chi * cE
def fluxLimitSlack (cE absF : Int) : Int := cE - absF

theorem total_fourforce_comm (glo ghi : Int) :
    totalFourForce glo ghi = totalFourForce ghi glo := Int.add_comm glo ghi

theorem closed_cell_energy_conserve (g0 : Int) : -g0 + g0 = 0 := Int.add_left_neg g0

theorem planck_equilibrium_zero (chi radB : Int) : planckResidual chi radB radB = 0 := by
  unfold planckResidual
  exact Int.sub_self (chi * radB)

theorem planck_emission_factor (chi radB cE : Int) :
    planckResidual chi radB cE = chi * (radB - cE) := by
  unfold planckResidual
  exact (Int.mul_sub chi radB cE).symm

theorem cooling_regime_pos {chi radB cE : Int} (hc : 0 < chi) (h : cE < radB) :
    0 < planckResidual chi radB cE := by
  rw [planck_emission_factor]
  exact Int.mul_pos hc (Int.sub_pos.mpr h)

theorem flux_limit_slack_nonneg {cE absF : Int} (h : absF <= cE) :
    0 <= fluxLimitSlack cE absF := Int.sub_nonneg.mpr h

theorem gas_density_pos {rho : Int} (hr : 1 <= rho) : 0 < rho :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hr

theorem species_mass_split (s rest tot : Int) (h : s + rest = tot) (hr : 0 <= rest) :
    s <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem multigroup_opacity_shift (k1 k2 c : Int) : (k1 + c) - (k2 + c) = k1 - k2 := by
  have ha : (k1 + c) - (k2 + c) = (k1 + c) + -(k2 + c) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 c (-k2 + -c)]
  rw [Int.add_comm (-k2) (-c), ← Int.add_assoc c (-c) (-k2), Int.add_right_neg, Int.zero_add]

theorem momentum_sq_nonneg (p : Int) : 0 <= p * p := by
  rcases Int.le_total 0 p with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -p := Int.neg_nonneg_of_nonpos h
    have hs : p * p = (-p) * (-p) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs]; exact Int.mul_nonneg hn hn

theorem photoreaction_rate_monotone {r1 r2 n : Int} (hr : r1 <= r2) (hn : 0 <= n) :
    r1 * n <= r2 * n := Int.mul_le_mul_of_nonneg_right hr hn

theorem zero_cross_section_rate (E : Int) : 0 * E = 0 := Int.zero_mul E

theorem group_count_step {g : Int} (hg : 0 <= g) : 0 < g + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hg)

theorem kinetic_energy_symm (v : Int) : (-v) * (-v) = v * v := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem frequency_bin_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem cfl_timestep_pos {dt : Int} (hd : 1 <= dt) : 0 < dt * dt := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hd
  exact Int.mul_pos hp hp

theorem radiation_pressure_comm (p1 p2 : Int) : p1 * p2 = p2 * p1 := Int.mul_comm p1 p2

theorem hydro_flux_gap {f1 f2 : Int} (h : f1 <= f2) : 0 <= f2 - f1 := Int.sub_nonneg.mpr h

theorem thermal_eq_cancel (q : Int) : q + -q = 0 := Int.add_right_neg q

theorem rhd_conservation_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end MultigroupRhdLoHiSplit
