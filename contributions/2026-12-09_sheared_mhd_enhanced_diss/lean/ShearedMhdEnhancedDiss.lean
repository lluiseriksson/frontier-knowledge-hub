/-
  arXiv:2612.10426 — Enhanced dissipation of the sheared magnetic field for 2D MHD
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ShearedMhdEnhancedDiss

def lorentzCross (ux uy hx hy : Int) : Int := hy * ux - uy * hx
def totalMhdEnergy (kin mag : Int) : Int := kin + mag
def enhancedDissRate (nu g2 : Int) : Int := -(nu * g2)

theorem parallel_lorentz_exchange_zero (ux uy lam : Int) :
    lorentzCross ux uy (lam * ux) (lam * uy) = 0 := by
  unfold lorentzCross
  rw [Int.mul_assoc lam uy ux, Int.mul_comm uy ux, ← Int.mul_assoc lam ux uy, Int.mul_comm (lam * ux) uy]
  exact Int.sub_self (uy * (lam * ux))

theorem mhd_energy_nonneg {kin mag : Int} (hk : 0 <= kin) (hm : 0 <= mag) :
    0 <= totalMhdEnergy kin mag := Int.add_nonneg hk hm

theorem mhd_energy_comm (kin mag : Int) :
    totalMhdEnergy kin mag = totalMhdEnergy mag kin := Int.add_comm kin mag

theorem enhanced_diss_nonpos {nu g2 : Int} (hn : 0 <= nu) (hg : 0 <= g2) :
    enhancedDissRate nu g2 <= 0 := by
  unfold enhancedDissRate
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg hn hg)

theorem pythagoras_mean_osc_nonneg (u0 uOsc2 : Int) (ho : 0 <= uOsc2) :
    0 <= 4 * (u0 * u0) + uOsc2 := by
  have sq : 0 <= u0 * u0 := by
    rcases Int.le_total 0 u0 with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -u0 := Int.neg_nonneg_of_nonpos h
      have hs : u0 * u0 = (-u0) * (-u0) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 4) sq) ho

theorem zero_viscosity_zero_diss (g2 : Int) : enhancedDissRate 0 g2 = 0 := by
  unfold enhancedDissRate
  rw [Int.zero_mul, Int.neg_zero]

theorem shear_coeff_unit_one : (1 : Int) * 1 = 1 := Int.mul_one 1

theorem wavenumber_nonzero_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem pressure_gauge_shift (p1 p2 c : Int) : (p1 + c) - (p2 + c) = p1 - p2 := by
  have ha : (p1 + c) - (p2 + c) = (p1 + c) + -(p2 + c) := Int.sub_eq_add_neg
  have hb : p1 - p2 = p1 + -p2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc p1 c (-p2 + -c)]
  rw [Int.add_comm (-p2) (-c), ← Int.add_assoc c (-c) (-p2), Int.add_right_neg, Int.zero_add]

theorem vorticity_sq_even (w : Int) : (-w) * (-w) = w * w := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem energy_split_bound (kin mag tot : Int) (h : kin + mag = tot) (hm : 0 <= mag) :
    kin <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hm

theorem dissipation_scale_monotone {g1 g2 nu : Int} (hg : g1 <= g2) (hn : 0 <= nu) :
    g1 * nu <= g2 * nu := Int.mul_le_mul_of_nonneg_right hg hn

theorem sobolev_exponent_gap {s s0 : Int} (h : s0 < s) : 0 < s - s0 := Int.sub_pos.mpr h

theorem flux_cancel_zero (b : Int) : b + -b = 0 := Int.add_right_neg b

theorem timescale_step_pos {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem reynolds_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem boundary_layer_pos {nu : Int} (hn : 1 <= nu) : 0 < nu * nu := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem initial_pert_slack {ein ep : Int} (h : ein <= ep) : 0 <= ep - ein :=
  Int.sub_nonneg.mpr h

theorem damping_sum_pos {d1 d2 : Int} (h1 : 0 < d1) (h2 : 0 < d2) : 0 < d1 + d2 :=
  Int.add_pos h1 h2

theorem mhd_stability_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end ShearedMhdEnhancedDiss
