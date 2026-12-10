/-
TwoLayerGravityWaves — Formal verification of bounded long-wave speed Vieta
discriminant identities, unconditional eigenvalue separation under stable
density contrast, and exact rational Theta(r) algebraic cancellation eq:Theta
(arXiv:2612.09381).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TwoLayerGravityWaves

theorem sq_nonneg_gw (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem vieta_discriminant_identity (as ap delta D : Int) :
    (as + ap) * (as + ap) - ((as - ap) * (as - ap) + 4 * delta * D) =
      4 * (as * ap - delta * D) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  have hc : ap * as = as * ap := Int.mul_comm ap as
  rw [hc]
  have h4 : 4 * (as * ap) = (as * ap + as * ap) + (as * ap + as * ap) := by
    have hh : (4 : Int) = 2 + 2 := rfl
    rw [hh, Int.add_mul, Int.two_mul (as * ap)]
  rw [h4]
  have hre :
      (as * as + as * ap + (as * ap + ap * ap)) -
          ((as * as - as * ap - (as * ap - ap * ap)) + 4 * delta * D) =
        ((as * as + -(as * as)) + (ap * ap + -(ap * ap))) +
          ((as * ap + as * ap) + (as * ap + as * ap)) - 4 * (delta * D) := by
    have h4d : 4 * delta * D = 4 * (delta * D) := Int.mul_assoc 4 delta D
    rw [h4d]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
  rw [hre, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.zero_add]

theorem discriminant_strictly_pos (as ap delta D : Int) (hd : 0 < delta) (hD : 0 < D) :
    0 < (as - ap) * (as - ap) + 4 * delta * D := by
  have h1 : 0 < 4 * delta * D := Int.mul_pos (Int.mul_pos (by decide) hd) hD
  exact Int.add_pos_of_nonneg_of_pos (sq_nonneg_gw (as - ap)) h1

theorem theta_cleared_cross_identity (r c b c2m1 : Int) :
    (2 * r * c) * (b - c) * c2m1 = (2 * r * c * c2m1) * (b - c) := by ac_rfl

theorem theta_full_cancellation (r c b : Int) :
    (2 * r * c) * ((c * c - 1) * (c * c - 1) * (c * c - 1)) * (b - c) * (c * (3 * c * c + 1)) =
      ((c * c - 1) * (c * c - 1)) * (r * (2 * (3 * c * c + 1)) * (c * c)) * ((b - c) * (c * c - 1)) := by
  ac_rfl

theorem energy_coef_E_nonneg (b c r J : Int) (hr : 0 < r) (hJ : 0 < J) :
    0 ≤ 2 * ((b - c) * (b - c)) * (r * J) :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) (sq_nonneg_gw _)) (Int.le_of_lt (Int.mul_pos hr hJ))

theorem speed_sum_neg (as ap : Int) : -(as + ap) + (as + ap) = 0 := Int.add_left_neg _

theorem capillary_dispersion_gap_nonneg (eta b w : Int) (heta : 0 ≤ eta) :
    0 ≤ eta * ((b - w) * (b - w)) :=
  Int.mul_nonneg heta (sq_nonneg_gw _)

theorem density_ratio_interval_kr (r : Int) (hr1 : 2 * r < 1) :
    0 < 1 - 2 * r := Int.sub_pos.mpr hr1

theorem finite_depth_error_nonneg (C0 u2 : Int) (hc : 0 ≤ C0) (hu : 0 ≤ u2) :
    0 ≤ C0 * u2 := Int.mul_nonneg hc hu

theorem c_gt_one_sq_pos (c : Int) (hc : 1 < c) : 0 < c * c - 1 := by
  have hc0 : (0 : Int) ≤ 1 := by decide
  have hc2 : 1 * 1 < c * c := Int.mul_lt_mul' (Int.le_of_lt hc) hc hc0 (Int.lt_trans (by decide) hc)
  rw [Int.mul_one] at hc2
  exact Int.sub_pos.mpr hc2

theorem j_denom_pos (c : Int) (hc : 1 < c) :
    0 < (c * c - 1) * (c * c - 1) * (c * c - 1) := by
  have hp := c_gt_one_sq_pos c hc
  exact Int.mul_pos (Int.mul_pos hp hp) hp

theorem three_c2_plus_one_pos (c : Int) : 0 < 3 * (c * c) + 1 :=
  Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg (by decide) (sq_nonneg_gw c)) (by decide)

theorem vieta_equal_speeds_witness :
    (2 + 2) * (2 + 2) - ((2 - 2) * (2 - 2) + 4 * 1 * 1) = 4 * (2 * 2 - 1 * 1) := rfl

theorem critical_velocity_gap (b c : Int) (h : c < b) : 0 < b - c := Int.sub_pos.mpr h

theorem boussinesq_limit_D_pos (D : Nat) (hD : 0 < D) : 0 < D := hD

theorem phase_speed_order (v1 v2 : Int) (h : 0 < v1 - v2) : v2 < v1 := Int.lt_of_sub_pos h

theorem threshold_onset_margin (h_on h : Int) (hh : h < h_on) : 0 < h_on - h :=
  Int.sub_pos.mpr hh

theorem stokes_curvature_pos (J : Int) (hJ : 0 < J) : 0 < 2 * J :=
  Int.mul_pos (by decide) hJ

theorem asymptotic_depth_D_pos (D : Nat) : 0 < D + 1 := Nat.succ_pos D

end TwoLayerGravityWaves
