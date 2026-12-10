/-!
Exact Init-only formalization of Thomson-scattering geometry width, column-density,
symmetric-wing, and spherical-diffusion relations for Little Red Dots (arXiv:2612.09829).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LrdThomsonScattering

def backlitWidthScaled (tau : Int) (sTemp : Int) : Int :=
  (190 + 330 * tau) * sTemp

def intrinsicFwhmScaled (onePlusMu : Int) (sT4 : Int) : Int :=
  1100 * onePlusMu * sT4

def reflFwhmScaled (tau0 : Int) (sTemp : Int) : Int :=
  (590 * tau0 + 680) * sTemp

theorem backlit_width_tau_step (tau sTemp : Int) :
    backlitWidthScaled (tau + 1) sTemp = backlitWidthScaled tau sTemp + 330 * sTemp := by
  unfold backlitWidthScaled
  simp only [Int.mul_add, Int.add_mul, Int.add_left_comm, Int.add_comm,
    Int.mul_one, Int.mul_assoc]

theorem backlit_width_tau_monotone (tau1 tau2 sTemp : Int) (ht : tau1 ≤ tau2) (hs : 0 ≤ sTemp) :
    backlitWidthScaled tau1 sTemp ≤ backlitWidthScaled tau2 sTemp := by
  unfold backlitWidthScaled
  have h1 : 190 + 330 * tau1 ≤ 190 + 330 * tau2 :=
    Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ht (by decide)) 190
  exact Int.mul_le_mul_of_nonneg_right h1 hs

theorem backlit_width_temp_monotone (tau s1 s2 : Int) (htau : 0 ≤ tau) (hs : s1 ≤ s2) :
    backlitWidthScaled tau s1 ≤ backlitWidthScaled tau s2 := by
  unfold backlitWidthScaled
  have h0 : 0 ≤ 190 + 330 * tau :=
    Int.add_nonneg (by decide) (Int.mul_nonneg (by decide) htau)
  exact Int.mul_le_mul_of_nonneg_left hs h0

theorem backlit_width_nonneg (tau sTemp : Int) (htau : 0 ≤ tau) (hs : 0 ≤ sTemp) :
    0 ≤ backlitWidthScaled tau sTemp := by
  unfold backlitWidthScaled
  exact Int.mul_nonneg (Int.add_nonneg (by decide) (Int.mul_nonneg (by decide) htau)) hs

theorem backlit_width_difference (t1 t2 s : Int) :
    backlitWidthScaled t2 s - backlitWidthScaled t1 s = 330 * (t2 - t1) * s := by
  unfold backlitWidthScaled
  have h1 : (190 + 330 * t2) * s + -(190 + 330 * t1) * s
      = (190 * s + -(190 * s)) + 330 * (t2 + -t1) * s := by
    simp only [Int.add_mul, Int.mul_add, Int.neg_add, Int.mul_neg, Int.neg_mul,
      Int.add_assoc, Int.add_left_comm, Int.mul_assoc]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_mul] at *
  refine Eq.trans h1 ?_
  rw [Int.add_right_neg, Int.zero_add]

theorem refl_exceeds_backlit (tau s : Int) (ht : 0 ≤ tau) (hs : 0 ≤ s) :
    backlitWidthScaled tau s ≤ reflFwhmScaled tau s := by
  unfold backlitWidthScaled reflFwhmScaled
  have h_diff : 190 + 330 * tau ≤ 590 * tau + 680 := by
    have h1 : 330 * tau ≤ 590 * tau := Int.mul_le_mul_of_nonneg_right (by decide) ht
    have h2 : 190 + 330 * tau ≤ 190 + 590 * tau := Int.add_le_add_left h1 190
    have h3 : 190 + 590 * tau ≤ 680 + 590 * tau := Int.add_le_add_right (by decide) (590 * tau)
    have h4 : 680 + 590 * tau = 590 * tau + 680 := Int.add_comm 680 (590 * tau)
    exact Int.le_trans h2 (Int.le_trans h3 (Int.le_of_eq h4))
  exact Int.mul_le_mul_of_nonneg_right h_diff hs

theorem refl_fwhm_tau_step (tau s : Int) :
    reflFwhmScaled (tau + 1) s = reflFwhmScaled tau s + 590 * s := by
  unfold reflFwhmScaled
  simp only [Int.mul_add, Int.add_mul, Int.add_assoc, Int.add_comm,
    Int.mul_one, Int.mul_assoc]

theorem intrinsic_fwhm_monotone (m1 m2 s : Int) (hm : m1 ≤ m2) (hs : 0 ≤ s) :
    intrinsicFwhmScaled m1 s ≤ intrinsicFwhmScaled m2 s := by
  unfold intrinsicFwhmScaled
  have h1 : 1100 * m1 ≤ 1100 * m2 := Int.mul_le_mul_of_nonneg_left hm (by decide)
  exact Int.mul_le_mul_of_nonneg_right h1 hs

theorem intrinsic_fwhm_nonneg (m s : Int) (hm : 0 ≤ m) (hs : 0 ≤ s) :
    0 ≤ intrinsicFwhmScaled m s := by
  unfold intrinsicFwhmScaled
  exact Int.mul_nonneg (Int.mul_nonneg (by decide) hm) hs

theorem wing_symmetry_cross_monotone (tau1 tau2 R1 R2 T dR vout v : Int)
    (ht : 0 ≤ tau1) (htau : tau1 ≤ tau2) (hR : R1 ≤ R2) (hR1 : 0 ≤ R1)
    (hT : 0 ≤ T) (h_wing : 3 * dR * vout * v * 6000 ≤ tau1 * R1 * T * 300 * 2000) :
    3 * dR * vout * v * 6000 ≤ tau2 * R2 * T * 300 * 2000 := by
  have hprod1 : tau1 * R1 ≤ tau2 * R2 := by
    have h1 : tau1 * R1 ≤ tau2 * R1 := Int.mul_le_mul_of_nonneg_right htau hR1
    have h2 : tau2 * R1 ≤ tau2 * R2 := Int.mul_le_mul_of_nonneg_left hR (Int.le_trans ht htau)
    exact Int.le_trans h1 h2
  have hprod2 : tau1 * R1 * T ≤ tau2 * R2 * T := Int.mul_le_mul_of_nonneg_right hprod1 hT
  have hprod3 : tau1 * R1 * T * 300 ≤ tau2 * R2 * T * 300 :=
    Int.mul_le_mul_of_nonneg_right hprod2 (by decide)
  have hprod4 : tau1 * R1 * T * 300 * 2000 ≤ tau2 * R2 * T * 300 * 2000 :=
    Int.mul_le_mul_of_nonneg_right hprod3 (by decide)
  exact Int.le_trans h_wing hprod4

theorem column_density_bracket (tau : Nat) (h1 : 1 ≤ tau) (h3 : tau ≤ 3) :
    3 ≤ 3 * tau ∧ 3 * tau ≤ 9 := by
  constructor
  · exact Nat.mul_le_mul_left 3 h1
  · exact Nat.mul_le_mul_left 3 h3

theorem optical_depth_to_column_add (t1 t2 : Int) :
    3 * (t1 + t2) = 3 * t1 + 3 * t2 :=
  Int.mul_add 3 t1 t2

theorem diffusion_flux_weight_nonneg (tau : Int) :
    0 ≤ 3 * (tau * tau) := by
  have hsq : 0 ≤ tau * tau := by
    cases Int.le_total 0 tau with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -tau := Int.neg_nonneg_of_nonpos h
      have hmul : 0 ≤ (-tau) * (-tau) := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hmul
      exact hmul
  exact Int.mul_nonneg (by decide) hsq

theorem diffusion_flux_step_identity (tau : Int) :
    3 * ((tau + 1) * (tau + 1)) - 3 * (tau * tau) = 6 * tau + 3 := by
  have h1 : 3 * ((tau + 1) * (tau + 1)) + -(3 * (tau * tau))
      = (3 * (tau * tau) + -(3 * (tau * tau))) + (6 * tau + 3) := by
    have hcoeff : (6 : Int) * tau = 3 * tau + 3 * tau := by
      have hc : (6 : Int) = 3 + 3 := rfl
      rw [hc, Int.add_mul]
    rw [hcoeff]
    simp only [Int.add_mul, Int.mul_add, Int.mul_one, Int.one_mul,
      Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [Int.sub_eq_add_neg]
  refine Eq.trans h1 ?_
  rw [Int.add_right_neg, Int.zero_add]

theorem critical_ne_quadratic_ratio (t : Nat) :
    t * t * 10000000 = 10000000 * (t * t) :=
  Nat.mul_comm (t * t) 10000000

theorem backlit_width_tau1_6000K :
    backlitWidthScaled 1 1 = 520 := rfl

theorem backlit_width_tau3_6000K :
    backlitWidthScaled 3 1 = 1180 := rfl

theorem refl_fwhm_tau2_6000K :
    reflFwhmScaled 2 1 = 1860 := rfl

theorem intrinsic_fwhm_exact :
    intrinsicFwhmScaled 3 1 = 3300 := rfl

theorem symmetric_wing_witness :
    3 * 1 * 300 * 2000 * 6000 ≤ 2 * 10 * 6000 * 300 * 2000 := by decide

end LrdThomsonScattering
