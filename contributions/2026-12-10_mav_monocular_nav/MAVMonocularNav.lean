/-
MAVMonocularNav — Formal verification of monocular micro-aerial vehicle
navigation identities: rational SO(2) Weierstrass identity
(1 - t^2)^2 + (2t)^2 = (1 + t^2)^2, general SO(2) velocity norm preservation
(c*u - s*v)^2 + (s*u + c*v)^2 = (c^2 + s^2)*(u^2 + v^2), inverse rotation
cancellation R(-t)*R(t), quadratic uncertainty growth sigma_0 + kappa*z^2,
and Euler velocity lag convex envelope (arXiv:2612.09237).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MAVMonocularNav

theorem weierstrass_so2_unit (t : Int) :
    (1 - t * t) * (1 - t * t) + (2 * t) * (2 * t) =
      (1 + t * t) * (1 + t * t) := by
  have h2 : (2 : Int) * t = t + t := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  simp only [Int.neg_add, Int.neg_neg, Int.one_mul, Int.mul_one]
  have hL : 1 + -(t * t) + (-(t * t) + t * t * (t * t)) + (t * t + t * t + (t * t + t * t)) =
      1 + t * t * (t * t) + t * t + t * t + ((t * t + -(t * t)) + (t * t + -(t * t))) := by ac_rfl
  have hR : 1 + t * t + (t * t + t * t * (t * t)) =
      1 + t * t * (t * t) + t * t + t * t := by ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem so2_norm_preserve (c s u v : Int) :
    (c * u - s * v) * (c * u - s * v) + (s * u + c * v) * (s * u + c * v) =
      (c * c + s * s) * (u * u + v * v) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
  simp only [Int.neg_add, Int.neg_neg]
  have cu2 : c * u * (c * u) = c * c * (u * u) := by ac_rfl
  have sv2 : s * v * (s * v) = s * s * (v * v) := by ac_rfl
  have su2 : s * u * (s * u) = s * s * (u * u) := by ac_rfl
  have cv2 : c * v * (c * v) = c * c * (v * v) := by ac_rfl
  have x1 : c * u * (s * v) = c * s * (u * v) := by ac_rfl
  have x2 : s * v * (c * u) = c * s * (u * v) := by ac_rfl
  have x3 : s * u * (c * v) = c * s * (u * v) := by ac_rfl
  have x4 : c * v * (s * u) = c * s * (u * v) := by ac_rfl
  rw [cu2, sv2, su2, cv2, x1, x2, x3, x4]
  have hL : c * c * (u * u) + -(c * s * (u * v)) + (-(c * s * (u * v)) + s * s * (v * v)) +
      (s * s * (u * u) + c * s * (u * v) + (c * s * (u * v) + c * c * (v * v))) =
      c * c * (u * u) + c * c * (v * v) + (s * s * (u * u) + s * s * (v * v)) +
      ((c * s * (u * v) + -(c * s * (u * v))) + (c * s * (u * v) + -(c * s * (u * v)))) := by ac_rfl
  have hR : c * c * (u * u) + s * s * (u * u) + (c * c * (v * v) + s * s * (v * v)) =
      c * c * (u * u) + c * c * (v * v) + (s * s * (u * u) + s * s * (v * v)) := by ac_rfl
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem so2_rational_norm_cleared (t u v : Int) :
    ((1 - t * t) * u - (2 * t) * v) * ((1 - t * t) * u - (2 * t) * v) +
      ((2 * t) * u + (1 - t * t) * v) * ((2 * t) * u + (1 - t * t) * v) =
      (1 + t * t) * (1 + t * t) * (u * u + v * v) := by
  rw [so2_norm_preserve, weierstrass_so2_unit]

theorem so2_inverse_offdiag_zero (c s : Int) :
    c * (-s) + s * c = 0 := by
  rw [Int.mul_neg, Int.mul_comm s c, Int.add_left_neg]

theorem depth_sigma_ge_base (s0 kap z : Int) (hk : 0 ≤ kap) :
    s0 ≤ s0 + kap * (z * z) := by
  have hz : 0 ≤ z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -z := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg z z]; exact Int.mul_nonneg hn hn
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hk hz)

theorem depth_affine_monotone (a b d1 d2 : Int) (ha : 0 ≤ a) (hd : d1 ≤ d2) :
    a * d1 + b ≤ a * d2 + b :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hd ha) b

theorem velocity_lag_convex_upper (tau dt v vc M : Int)
    (h0 : 0 ≤ dt) (hle : dt ≤ tau) (hv : v ≤ M) (hvc : vc ≤ M) :
    (tau - dt) * v + dt * vc ≤ tau * M := by
  have ht : 0 ≤ tau - dt := Int.sub_nonneg_of_le hle
  have hsum := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv ht) (Int.mul_le_mul_of_nonneg_left hvc h0)
  rw [← Int.add_mul, Int.sub_eq_add_neg] at hsum
  have hre : tau + -dt + dt = tau := by
    have hr : tau + -dt + dt = tau + (-dt + dt) := by ac_rfl
    rw [hr, Int.add_left_neg, Int.add_zero]
  rw [hre] at hsum
  exact hsum

theorem velocity_lag_convex_lower (tau dt v vc m : Int)
    (h0 : 0 ≤ dt) (hle : dt ≤ tau) (hv : m ≤ v) (hvc : m ≤ vc) :
    tau * m ≤ (tau - dt) * v + dt * vc := by
  have ht : 0 ≤ tau - dt := Int.sub_nonneg_of_le hle
  have hsum := Int.add_le_add (Int.mul_le_mul_of_nonneg_left hv ht) (Int.mul_le_mul_of_nonneg_left hvc h0)
  rw [← Int.add_mul, Int.sub_eq_add_neg] at hsum
  have hre : tau + -dt + dt = tau := by
    have hr : tau + -dt + dt = tau + (-dt + dt) := by ac_rfl
    rw [hr, Int.add_left_neg, Int.add_zero]
  rw [hre] at hsum
  exact hsum

theorem yaw_rate_scale_bound (w u : Int) (hw : 0 ≤ w) (hu : u ≤ 1) :
    w * u ≤ w := by
  have hm := Int.mul_le_mul_of_nonneg_left hu hw
  rw [Int.mul_one] at hm
  exact hm

theorem floor_height_margin_nonneg (z zf : Int) (h : zf < z) :
    0 < z - zf := Int.sub_pos_of_lt h

theorem camera_bearing_centered (x : Int) :
    (2 * x - 1) + (1 - 2 * x) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have hre : 2 * x + -1 + (1 + -(2 * x)) = (2 * x + -(2 * x)) + (-1 + 1) := by ac_rfl
  rw [hre, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem body_frame_translation_cancel (xi vb : Int) :
    (xi - vb) + vb = xi := by
  rw [Int.sub_eq_add_neg]
  have hre : xi + -vb + vb = xi + (-vb + vb) := by ac_rfl
  rw [hre, Int.add_left_neg, Int.add_zero]

theorem mav_max_speed_nonneg (vm : Int) (h : 0 < vm) : 0 < vm * vm := Int.mul_pos h h

theorem depth_noise_bias_add (b0 b1 z : Int) (h0 : 0 ≤ b0) (h1 : 0 ≤ b1) (hz : 0 ≤ z) :
    0 ≤ b0 + b1 * z := Int.add_nonneg h0 (Int.mul_nonneg h1 hz)

theorem frame_dim_2d : (1 : Nat) + 1 = 2 := rfl

theorem lag_step_positive_dt (dt : Int) (h : 0 < dt) : 0 ≤ dt := Int.le_of_lt h

theorem so2_weierstrass_witness :
    (1 - (2 : Int) * 2) * (1 - 2 * 2) + (2 * 2) * (2 * 2) = (1 + 2 * 2) * (1 + 2 * 2) := rfl

theorem so2_norm_witness_345 :
    (4 : Int) * (3 * 3 + 4 * 4) = 100 := rfl

theorem depth_sigma_witness :
    (10 : Int) + 5 * (4 * 4) = 90 := rfl

theorem velocity_lag_witness :
    (5 - 1 : Int) * 2 + 1 * 4 = 12 ∧ 12 ≤ 5 * 4 := by decide

end MAVMonocularNav
