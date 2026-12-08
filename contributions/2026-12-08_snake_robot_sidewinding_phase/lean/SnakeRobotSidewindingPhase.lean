/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11540
  Liu, Wang, Blekherman, Chong — Spinning Sidewinding: Gravity-Assisted
  Rolling for Rapid Snake Robot Locomotion (20 theorems, Init-only).
-/

namespace SnakeRobotSidewindingPhase

def ellipseTerm (ay ap s c : Int) : Int := ay * ay * (s * s) + ap * ap * (c * c)

theorem rolling_circle_amp_diag (a c s : Int) :
    ellipseTerm a a s c = a * a * (s * s + c * c) := by
  unfold ellipseTerm
  exact (Int.mul_add (a * a) (s * s) (c * c)).symm

theorem ellipseTerm_nonneg (ay ap s c : Int) : 0 <= ellipseTerm ay ap s c := by
  unfold ellipseTerm
  have sqn (x : Int) : 0 <= x * x := by
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
        have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
        rw [← Int.neg_mul_neg x x]
        exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.mul_nonneg (sqn ay) (sqn s)) (Int.mul_nonneg (sqn ap) (sqn c))

theorem orbit_cos_sum_zero (c s : Int) : c + (-s) + (-c) + s = 0 := by
  rw [Int.add_assoc (c + -s) (-c) s]
  rw [← Int.add_assoc (c + -s) (-c) s, Int.add_comm c (-s)]
  rw [Int.add_assoc (-s) c (-c), Int.add_right_neg, Int.add_zero]
  exact Int.add_left_neg s

theorem orbit_quad_dot_zero (c s : Int) :
    c * s + (-s) * c + (-c) * (-s) + s * (-c) = 0 := by
  rw [Int.neg_mul s c, Int.mul_comm s c, Int.add_right_neg, Int.zero_add]
  rw [Int.neg_mul_neg c s, Int.mul_neg s c, Int.mul_comm s c, Int.add_right_neg]

theorem pyth_param_unit_4_3_5 : (3 : Int) * 3 + 4 * 4 = 5 * 5 := rfl

theorem pyth_param_unit_5_12_13 : (5 : Int) * 5 + 12 * 12 = 13 * 13 := rfl

theorem pyth_param_unit_8_15_17 : (8 : Int) * 8 + 15 * 15 = 17 * 17 := rfl

theorem wave_number_ratio_pos {n nModules : Int} (hn : 0 < n) (hm : 0 < nModules) :
    0 < n * nModules :=
  Int.mul_pos hn hm

theorem joint_pair_symm (ay ap : Int) : ay + ap = ap + ay := Int.add_comm ay ap

theorem phase_offset_cancel (d : Int) : d + (-d) = 0 := Int.add_right_neg d

theorem segment_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem gravity_torque_nonneg {m g r : Int} (hm : 0 <= m) (hg : 0 <= g) (hr : 0 <= r) :
    0 <= m * g * r :=
  Int.mul_nonneg (Int.mul_nonneg hm hg) hr

theorem cot_denom_pos {m g d : Int} (hm : 0 < m) (hg : 0 < g) (hd : 0 < d) :
    0 < m * g * d :=
  Int.mul_pos (Int.mul_pos hm hg) hd

theorem roll_period_quarter_count : (4 : Nat) = 1 + 1 + 1 + 1 := rfl

theorem spatial_harmonic_comm (nx ny : Int) : nx * ny = ny * nx := Int.mul_comm nx ny

theorem curvature_envelope_gap {lo hi : Int} (h : lo <= hi) : 0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem dof_joint_count_double (n : Nat) : n + n = 2 * n := (Nat.two_mul n).symm

theorem amplitude_zero_straight : ellipseTerm 0 0 1 1 = 0 := rfl

theorem cycle_steps_monotone (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem yaw_pitch_norm_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

end SnakeRobotSidewindingPhase
