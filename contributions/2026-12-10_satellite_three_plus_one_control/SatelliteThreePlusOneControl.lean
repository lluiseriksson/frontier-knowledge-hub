namespace SatelliteThreePlusOneControl

theorem cross_orthogonality_zero (m1 m2 m3 b1 b2 b3 : Int) :
    (m2 * b3 - m3 * b2) * b1 + (m3 * b1 - m1 * b3) * b2 + (m1 * b2 - m2 * b1) * b3 = 0 := by
  have h1 : (m2 * b3 - m3 * b2) * b1 = m2 * b3 * b1 - m3 * b2 * b1 := Int.sub_mul _ _ _
  have h2 : (m3 * b1 - m1 * b3) * b2 = m3 * b1 * b2 - m1 * b3 * b2 := Int.sub_mul _ _ _
  have h3 : (m1 * b2 - m2 * b1) * b3 = m1 * b2 * b3 - m2 * b1 * b3 := Int.sub_mul _ _ _
  rw [h1, h2, h3]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have p1 : m3 * b2 * b1 = m3 * b1 * b2 := by ac_rfl
  have p2 : m1 * b3 * b2 = m1 * b2 * b3 := by ac_rfl
  have p3 : m2 * b1 * b3 = m2 * b3 * b1 := by ac_rfl
  rw [p1, p2, p3]
  have grp :
      (m2 * b3 * b1 + -(m3 * b1 * b2)) + (m3 * b1 * b2 + -(m1 * b2 * b3)) +
        (m1 * b2 * b3 + -(m2 * b3 * b1)) =
      (m2 * b3 * b1 + -(m2 * b3 * b1)) + (-(m3 * b1 * b2) + m3 * b1 * b2) +
        (-(m1 * b2 * b3) + m1 * b2 * b3) := by ac_rfl
  rw [grp]
  have z1 : m2 * b3 * b1 + -(m2 * b3 * b1) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -(m3 * b1 * b2) + m3 * b1 * b2 = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have z3 : -(m1 * b2 * b3) + m1 * b2 * b3 = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [z1, z2, z3, Int.add_zero, Int.add_zero]

theorem combined_authority_det_pos (bz : Int) (h : bz < 0 ∨ 0 < bz) :
    0 < bz * bz := by
  match h with
  | Or.inr hp => exact Int.mul_pos hp hp
  | Or.inl hn =>
    have hnn := Int.neg_pos_of_neg hn
    have hm := Int.mul_pos hnn hnn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem box_constraint_midpoint_sum (lo hi : Int) (h : lo <= hi) :
    2 * lo <= lo + hi := by
  rw [Int.two_mul]
  exact Int.add_le_add_left h lo

theorem wheel_momentum_update (h0 dv : Int) :
    (h0 + dv) - dv = h0 :=
  Int.add_sub_cancel h0 dv

theorem desaturation_reduces_momentum (h0 d : Int) (hd : 0 < d) :
    h0 - d < h0 := by
  have h1 : h0 < h0 + d := Int.lt_add_of_pos_right h0 hd
  have h2 := Int.sub_lt_sub_right h1 d
  rw [Int.add_sub_cancel] at h2
  exact h2

theorem reaction_wheel_count_gain : (3 : Nat) + 1 = 4 := rfl

theorem full_wheel_count : (3 : Nat) + 3 = 6 := rfl

theorem magnetorquer_three_axes : (3 : Nat) + 0 = 3 := rfl

theorem attitude_error_improvement (e0 e1 : Nat) (h : e1 < e0) :
    e1 <= e0 :=
  Nat.le_of_lt h

theorem combined_torque_sum_comm (tm tw : Int) :
    tm + tw = tw + tm :=
  Int.add_comm tm tw

theorem torque_linearity (k u1 u2 : Int) :
    k * (u1 + u2) = k * u1 + k * u2 :=
  Int.mul_add k u1 u2

theorem torque_negation (a u : Int) :
    -(a * u) = a * (-u) :=
  (Int.mul_neg a u).symm

theorem skew_antisymmetric_diag : (0 : Int) = -(0 : Int) := rfl

theorem dipole_moment_zero_cmd (b : Int) :
    0 * b = 0 :=
  Int.zero_mul b

theorem inertia_pos_scalar (j w : Int) (hj : 0 < j) (hw : 0 < w) :
    0 < j * w :=
  Int.mul_pos hj hw

theorem sample_step_nonneg (dt : Nat) :
    0 <= dt :=
  Nat.zero_le dt

theorem quaternion_unit_norm_sq : (1 : Int) * 1 = 1 := rfl

theorem vector_error_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem finite_horizon_steps_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem unloaded_momentum_conservation (h tau_ext tau_mtq : Int)
    (hbal : tau_ext = tau_mtq) :
    h + tau_ext - tau_mtq = h := by
  rw [hbal, Int.add_sub_cancel]

end SatelliteThreePlusOneControl
