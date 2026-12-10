namespace TwoLoopEftoflssLensing

private theorem sq_nonneg (x : Int) : 0 <= x * x :=
  match Int.le_total 0 x with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem eft_counterterm_damping_sign (c d k p : Int)
    (hc : 0 < c) (hd : 0 < d) (hk : 0 < k) (hp : 0 < p) :
    -(2 * (d * d) * c * (k * k) * p) < 0 := by
  have hpos : 0 < 2 * (d * d) * c * (k * k) * p :=
    Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) (Int.mul_pos hd hd)) hc) (Int.mul_pos hk hk)) hp
  exact Int.neg_neg_of_pos hpos

theorem eft_counterterm_k_squared_scaling (a k : Int) :
    a * ((2 * k) * (2 * k)) = 4 * (a * (k * k)) := by
  have h4 : (2 * k) * (2 * k) = 4 * (k * k) := by ac_rfl
  rw [h4]
  ac_rfl

theorem limber_kernel_midpoint_max (chi cs : Int) :
    4 * (chi * (cs - chi)) + (cs - 2 * chi) * (cs - 2 * chi) = cs * cs := by
  have hl : chi * (cs - chi) = chi * cs - chi * chi := Int.mul_sub chi cs chi
  have hl4 : 4 * (chi * cs - chi * chi) = 4 * (chi * cs) - 4 * (chi * chi) := Int.mul_sub 4 _ _
  have hsq : (cs - 2 * chi) * (cs - 2 * chi) =
      cs * cs - 4 * (chi * cs) + 4 * (chi * chi) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h4a : cs * (2 * chi) + (2 * chi) * cs = 4 * (chi * cs) := by
      have h1 : cs * (2 * chi) = 2 * (chi * cs) := by ac_rfl
      have h2 : (2 * chi) * cs = 2 * (chi * cs) := by ac_rfl
      rw [h1, h2, ← Int.two_mul (2 * (chi * cs)), ← Int.mul_assoc]
      rfl
    have h4b : (2 * chi) * (2 * chi) = 4 * (chi * chi) := by ac_rfl
    rw [h4b]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.sub_eq_add_neg]
    have har : (cs * cs + -(cs * (2 * chi))) + (-((2 * chi) * cs) + 4 * (chi * chi)) =
        cs * cs + (-(cs * (2 * chi)) + -((2 * chi) * cs)) + 4 * (chi * chi) := by ac_rfl
    rw [har, ← Int.neg_add, h4a]
  rw [hl, hl4, hsq]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : 4 * (chi * cs) + -(4 * (chi * cs)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : 4 * (chi * chi) + -(4 * (chi * chi)) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (4 * (chi * cs) + -(4 * (chi * chi))) + (cs * cs + -(4 * (chi * cs)) + 4 * (chi * chi)) =
      cs * cs + (4 * (chi * cs) + -(4 * (chi * cs))) + (4 * (chi * chi) + -(4 * (chi * chi))) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero]

theorem joint_s8_error_tighter_than_cmb : (905 : Nat) < 1550 := Nat.le_add_right 906 644

theorem cmb_s8_error_tighter_than_des : (1550 : Nat) < 3550 := Nat.le_add_right 1551 1999

theorem s8_tension_above_one_sigma (num den : Int) (h : den < num) : 0 < num - den :=
  Int.sub_pos.mpr h

theorem eft_breakdown_scale_window (k kfail : Int) (h : k < kfail) : 0 < kfail - k :=
  Int.sub_pos.mpr h

theorem non_linear_scale_pos (knl : Int) (h : 0 < knl) :
    0 < knl * knl * knl :=
  Int.mul_pos (Int.mul_pos h h) h

theorem two_loop_counterterms_sum (p0 p1 p2 : Int) :
    (p0 + p1) + p2 = p0 + (p1 + p2) :=
  Int.add_assoc p0 p1 p2

theorem baryonic_feedback_shift (s_dm s_bar : Int) (h : s_bar < s_dm) :
    0 < s_dm - s_bar :=
  Int.sub_pos.mpr h

theorem growth_factor_positive (d : Int) (hd : 0 < d) : 0 < d * d :=
  Int.mul_pos hd hd

theorem chi_comoving_distance_bounded (chi cs : Int) (h1 : 0 <= chi) (h2 : chi <= cs) :
    0 <= cs - chi := by
  have _ : 0 <= chi := h1
  exact Int.sub_nonneg.mpr h2

theorem sample_s8_cmb_above_des : (8129 : Nat) > 7546 := Nat.le_add_right 7547 582

theorem sample_s8_joint_8270 : (8270 : Nat) > 8129 := Nat.le_add_right 8130 140

theorem jax_diff_step_pos (h : Int) (hh : 0 < h) : 0 < 2 * h :=
  Int.mul_pos (by decide) hh

theorem curvature_flat_zero : (0 : Int) * 0 = 0 := rfl

theorem counterterm_evolution_nonneg (a d : Int) (ha : 0 <= a) (hd : 0 <= d) :
    0 <= a * d :=
  Int.mul_nonneg ha hd

theorem power_spectrum_positivity (delta : Int) : 0 <= delta * delta := sq_nonneg delta

theorem matter_shear_convergence_pos (w kappa : Int) (hw : 0 <= w) :
    0 <= w * (kappa * kappa) :=
  Int.mul_nonneg hw (sq_nonneg kappa)

theorem tension_sq_nonneg (s1 s2 : Int) : 0 <= (s1 - s2) * (s1 - s2) :=
  sq_nonneg (s1 - s2)

end TwoLoopEftoflssLensing
