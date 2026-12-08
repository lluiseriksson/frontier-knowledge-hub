namespace PlasmaflowTokamakElmFlow

/-! Constructive Init-only formalization (zero axioms) of Flow Matching schedules & TCV benchmarks from
    arXiv:2612.09728: "PLASMAFLOW: Data-driven simulation of tokamak plasma diagnostics". -/

-- Conditional Flow Matching linear interpolant x^tau = (1 - tau)*x^0 + tau*x^1 (scaled by D > 0)
def flowStateScaled (d t_num x0 x1 : Nat) : Nat :=
  (d - t_num) * x0 + t_num * x1

theorem theorem_01_flow_midpoint_half (x0 x1 : Nat) :
    flowStateScaled 2 1 x0 x1 = x0 + x1 := by
  unfold flowStateScaled
  rw [Nat.one_mul, Nat.one_mul]

theorem theorem_02_flow_endpoint_zero (d x0 x1 : Nat) :
    flowStateScaled d 0 x0 x1 = d * x0 := by
  unfold flowStateScaled
  rw [Nat.sub_zero, Nat.zero_mul, Nat.add_zero]

theorem theorem_03_flow_endpoint_one (d x0 x1 : Nat) :
    flowStateScaled d d x0 x1 = d * x1 := by
  unfold flowStateScaled
  rw [Nat.sub_self, Nat.zero_mul, Nat.zero_add]

theorem theorem_04_flow_affine_convex_bound_upper (d t_num x0 x1 m : Nat)
    (ht : t_num <= d) (hx0 : x0 <= m) (hx1 : x1 <= m) :
    flowStateScaled d t_num x0 x1 <= d * m := by
  unfold flowStateScaled
  have h1 : (d - t_num) * x0 <= (d - t_num) * m := Nat.mul_le_mul_left (d - t_num) hx0
  have h2 : t_num * x1 <= t_num * m := Nat.mul_le_mul_left t_num hx1
  calc
    (d - t_num) * x0 + t_num * x1
      <= (d - t_num) * m + t_num * m := Nat.add_le_add h1 h2
    _ = ((d - t_num) + t_num) * m := by rw [← Nat.add_mul]
    _ = d * m := by rw [Nat.sub_add_cancel ht]

theorem theorem_05_flow_affine_convex_bound_lower (d t_num x0 x1 m : Nat)
    (ht : t_num <= d) (hx0 : m <= x0) (hx1 : m <= x1) :
    d * m <= flowStateScaled d t_num x0 x1 := by
  unfold flowStateScaled
  have h1 : (d - t_num) * m <= (d - t_num) * x0 := Nat.mul_le_mul_left (d - t_num) hx0
  have h2 : t_num * m <= t_num * x1 := Nat.mul_le_mul_left t_num hx1
  calc
    d * m = ((d - t_num) + t_num) * m := by rw [Nat.sub_add_cancel ht]
    _ = (d - t_num) * m + t_num * m := by rw [Nat.add_mul]
    _ <= (d - t_num) * x0 + t_num * x1 := Nat.add_le_add h1 h2

theorem theorem_06_flow_constant_velocity_step (d t1 dt x0 x1 : Nat)
    (ht : t1 + dt <= d) (hx : x0 <= x1) :
    flowStateScaled d t1 x0 x1 + dt * (x1 - x0) = flowStateScaled d (t1 + dt) x0 x1 := by
  unfold flowStateScaled
  -- Wait: use (d - t1) = (d - (t1 + dt)) + dt from ht!
  have hrem : (d - t1) = (d - (t1 + dt)) + dt := by
    have ha : (d - (t1 + dt)) + (t1 + dt) = d := Nat.sub_add_cancel ht
    have hb : (d - (t1 + dt) + dt) + t1 = d := by
      calc
        (d - (t1 + dt) + dt) + t1 = (d - (t1 + dt)) + (dt + t1) := by rw [Nat.add_assoc]
        _ = (d - (t1 + dt)) + (t1 + dt) := by rw [Nat.add_comm dt t1]
        _ = d := ha
    have hc := congrArg (fun z => z - t1) hb
    rw [Nat.add_sub_cancel] at hc
    exact hc.symm
  have hvel : dt * x0 + dt * (x1 - x0) = dt * x1 := by
    rw [← Nat.mul_add, Nat.add_comm x0 (x1 - x0), Nat.sub_add_cancel hx]
  calc
    (d - t1) * x0 + t1 * x1 + dt * (x1 - x0)
      = ((d - (t1 + dt)) + dt) * x0 + t1 * x1 + dt * (x1 - x0) := by rw [hrem]
    _ = (d - (t1 + dt)) * x0 + dt * x0 + t1 * x1 + dt * (x1 - x0) := by rw [Nat.add_mul]
    _ = (d - (t1 + dt)) * x0 + t1 * x1 + (dt * x0 + dt * (x1 - x0)) := by
          rw [Nat.add_assoc ((d - (t1 + dt)) * x0) (dt * x0) (t1 * x1),
              Nat.add_comm (dt * x0) (t1 * x1),
              ← Nat.add_assoc ((d - (t1 + dt)) * x0) (t1 * x1) (dt * x0),
              Nat.add_assoc ((d - (t1 + dt)) * x0 + t1 * x1) (dt * x0) (dt * (x1 - x0))]
    _ = (d - (t1 + dt)) * x0 + t1 * x1 + dt * x1 := by rw [hvel]
    _ = (d - (t1 + dt)) * x0 + (t1 + dt) * x1 := by
          rw [Nat.add_assoc ((d - (t1 + dt)) * x0) (t1 * x1) (dt * x1), ← Nat.add_mul]

-- Time-warped quadratic Euler schedule (rho = 2, N steps):
-- N^2 * tau_i = N^2 - (N - i)^2, step N^2 * delta_i = 2*(N - i) - 1
def warpedNum (n i : Nat) : Nat := n * n - (n - i) * (n - i)
def warpedStepNum (n i : Nat) : Nat := 2 * (n - i) - 1

theorem theorem_07_warped_schedule_zero (n : Nat) :
    warpedNum n 0 = 0 := by
  unfold warpedNum
  rw [Nat.sub_zero, Nat.sub_self]

theorem theorem_08_warped_schedule_end (n : Nat) :
    warpedNum n n = n * n := by
  unfold warpedNum
  rw [Nat.sub_self, Nat.zero_mul, Nat.sub_zero]

theorem theorem_09_warped_step_telescope (n i : Nat) (hi : i + 1 <= n) :
    warpedNum n i + warpedStepNum n i = warpedNum n (i + 1) := by
  unfold warpedNum warpedStepNum
  have h1 : 1 <= n - i := by
    have := Nat.sub_le_sub_right hi i
    rw [Nat.add_sub_cancel_left] at this
    exact this
  have hn_i : i <= n := Nat.le_trans (Nat.le_succ i) hi
  have hk_eq : n - i = (n - (i + 1)) + 1 := by
    rw [← Nat.sub_sub, Nat.sub_add_cancel h1]
  have hstep_id : warpedStepNum n i = 2 * (n - (i + 1)) + 1 := by
    unfold warpedStepNum
    rw [hk_eq, Nat.mul_add, Nat.mul_one]
    rfl
  -- Now we have n^2 - (k+1)^2 + (2k+1) = n^2 - k^2 since (k+1)^2 <= n^2
  have hle_big : (n - i) * (n - i) <= n * n :=
    Nat.mul_le_mul (Nat.sub_le n i) (Nat.sub_le n i)
  have hle_small : (n - (i + 1)) * (n - (i + 1)) <= n * n :=
    Nat.mul_le_mul (Nat.sub_le n (i + 1)) (Nat.sub_le n (i + 1))
  have hm_sq : (n - i) * (n - i) = (n - (i + 1)) * (n - (i + 1)) + warpedStepNum n i := by
    calc
      (n - i) * (n - i) = ((n - (i + 1)) + 1) * ((n - (i + 1)) + 1) := by rw [hk_eq]
      _ = (n - (i + 1)) * (n - (i + 1)) + (n - (i + 1)) + ((n - (i + 1)) + 1) := by
            rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      _ = (n - (i + 1)) * (n - (i + 1)) + (2 * (n - (i + 1)) + 1) := by
            rw [Nat.add_assoc ((n - (i + 1)) * _), ← Nat.add_assoc (n - (i + 1)) (n - (i + 1)) 1,
                ← Nat.two_mul (n - (i + 1))]
      _ = (n - (i + 1)) * (n - (i + 1)) + (2 * (n - i) - 1) := by
            -- reuse hstep_id cleanly without unfolding twice
            have : warpedStepNum n i = 2 * (n - i) - 1 := rfl
            rw [← this, hstep_id]
  have hn_unused : i <= n := hn_i
  let _ := hn_unused
  -- Cancel (n^2 - (k+1)^2) via Nat.sub_add_cancel hle_big and hle_small
  have hc : (n * n - (n - i) * (n - i) + (2 * (n - i) - 1)) + (n - (i + 1)) * (n - (i + 1))
          = (n * n - (n - (i + 1)) * (n - (i + 1))) + (n - (i + 1)) * (n - (i + 1)) := by
    rw [Nat.sub_add_cancel hle_small,
        Nat.add_assoc (n * n - (n - i) * (n - i)) (2 * (n - i) - 1),
        Nat.add_comm (2 * (n - i) - 1) ((n - (i + 1)) * (n - (i + 1)))]
    have hstep2 : (n - (i + 1)) * (n - (i + 1)) + (2 * (n - i) - 1) = (n - i) * (n - i) :=
      hm_sq.symm
    rw [hstep2, Nat.sub_add_cancel hle_big]
  exact Nat.add_right_cancel hc

theorem theorem_10_warped_step_shrinks_strictly (n i : Nat) (hi : i + 2 <= n) :
    warpedStepNum n (i + 1) + 2 = warpedStepNum n i := by
  unfold warpedStepNum
  have h1 : 2 <= n - i := by
    have := Nat.sub_le_sub_right hi i
    rw [Nat.add_sub_cancel_left] at this
    exact this
  have hpos : 1 <= n - (i + 1) := by
    rw [← Nat.sub_sub]
    have := Nat.sub_le_sub_right h1 1
    exact this
  have hstep : n - i = (n - (i + 1)) + 1 := by
    rw [← Nat.sub_sub n i 1, Nat.sub_add_cancel (Nat.le_trans (by decide) h1)]
  rw [hstep, Nat.mul_add, Nat.mul_one]
  -- 2 * k - 1 + 2 = 2 * k + 1 = 2 * k + 2 - 1 when 1 <= 2*k!
  have h2k : 1 <= 2 * (n - (i + 1)) := by
    calc
      1 <= 2 * 1 := by decide
      _ <= 2 * (n - (i + 1)) := Nat.mul_le_mul_left 2 hpos
  calc
    (2 * (n - (i + 1)) - 1) + 2
      = (2 * (n - (i + 1)) - 1) + 1 + 1 := by rw [Nat.add_assoc]
    _ = 2 * (n - (i + 1)) + 1 := by rw [Nat.sub_add_cancel h2k]
    _ = 2 * (n - (i + 1)) + 2 - 1 := rfl

-- Architecture & rollout timing identities (TCV 10 kHz = 10 samples/ms, L = 256)
theorem theorem_11_unet_channel_stack :
    5 + 1 + 3 = 9 ∧ 2 * 256 = 512 := by
  decide

theorem theorem_12_rollout_window_timing_scaled :
    12 * 256 = 3072 ∧ 94 * 256 = 24064 := by
  decide

theorem theorem_13_warped_120_steps_concrete :
    warpedNum 120 0 = 0 ∧
    warpedNum 120 60 = 10800 ∧
    warpedNum 120 120 = 14400 ∧
    warpedStepNum 120 0 = 239 ∧
    warpedStepNum 120 119 = 1 := by
  decide

-- Table 1 benchmark inequalities (scaled x100 for OT/dN, x1000 for Mode Dice):
-- PlasmaFlow Early: (6669, 6359, 230, 2104, 799) | Late: (10894, 8325, 244, 2744, 735)
theorem theorem_14_pd_ot_early_and_late_best :
    6669 < 12118 ∧ 12118 < 14101 ∧ 14101 < 14933 ∧ 14933 < 16296 ∧
    10894 < 19019 ∧ 19019 < 20547 ∧ 20547 < 20768 ∧ 20768 < 22159 := by
  decide

theorem theorem_15_pd_count_early_and_late_best :
    6359 < 9679 ∧ 9679 < 12502 ∧ 12502 < 16500 ∧ 16500 < 30265 ∧
    8325 < 10353 ∧ 10353 < 11856 ∧ 11856 < 16688 ∧ 16688 < 30100 := by
  decide

theorem theorem_16_dml_ot_early_and_late_best :
    230 < 468 ∧ 468 < 825 ∧ 825 < 1072 ∧ 1072 < 1308 ∧
    244 < 485 ∧ 485 < 963 ∧ 963 < 1067 ∧ 1067 < 1548 := by
  decide

theorem theorem_17_dml_count_early_and_late_best :
    2104 < 10628 ∧ 10628 < 16628 ∧ 16628 < 19644 ∧ 19644 < 24549 ∧
    2744 < 12056 ∧ 12056 < 16442 ∧ 16442 < 20421 ∧ 20421 < 25798 := by
  decide

theorem theorem_18_mode_dice_early_and_late_best :
    476 < 537 ∧ 537 < 671 ∧ 671 < 750 ∧ 750 < 778 ∧ 778 < 799 ∧
    362 < 380 ∧ 380 < 507 ∧ 507 < 533 ∧ 533 < 643 ∧ 643 < 735 := by
  decide

-- Headline result: PlasmaFlow LATE half still outperforms EVERY baseline's EARLY half on all 4 peak metrics!
theorem theorem_19_late_plasmaflow_beats_all_early_baselines :
    (10894 < 12118 ∧ 10894 < 14101 ∧ 10894 < 14933 ∧ 10894 < 16296) ∧
    (8325 < 9679 ∧ 8325 < 12502 ∧ 8325 < 16500 ∧ 8325 < 30265) ∧
    (244 < 468 ∧ 244 < 825 ∧ 244 < 1072 ∧ 244 < 1308) ∧
    (2744 < 10628 ∧ 2744 < 16628 ∧ 2744 < 19644 ∧ 2744 < 24549) := by
  decide

theorem theorem_20_unet_peak_count_fold_reductions :
    -- 2x <= PD early/late reduction <= 3x; 7x <= DML early/late reduction <= 10x
    2 * 6359 <= 16500 ∧ 16500 <= 3 * 6359 ∧
    2 * 8325 <= 16688 ∧ 16688 <= 3 * 8325 ∧
    7 * 2104 <= 19644 ∧ 19644 <= 10 * 2104 ∧
    7 * 2744 <= 20421 ∧ 20421 <= 8 * 2744 := by
  decide

end PlasmaflowTokamakElmFlow
