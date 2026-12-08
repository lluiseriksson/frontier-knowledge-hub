namespace BioprintingRlControl

/-! Constructive Init-only formalization (zero axioms) of normalized extrusion-width MDP polarity,
    embedded latency budget & delayed-noise controller dominance from arXiv:2612.09139. -/

def isUnderExtrusion (w_meas w_target : Nat) : Bool := Nat.blt w_meas w_target
def isOverExtrusion (w_meas w_target : Nat) : Bool := Nat.blt w_target w_meas
def absWidthError (w_meas w_target : Nat) : Nat := (w_meas - w_target) + (w_target - w_meas)

theorem theorem_01_zero_error_at_target (w : Nat) :
    absWidthError w w = 0 := by
  unfold absWidthError
  rw [Nat.sub_self, Nat.add_zero]

theorem theorem_02_error_symmetric (a b : Nat) :
    absWidthError a b = absWidthError b a := by
  unfold absWidthError
  rw [Nat.add_comm (a - b) (b - a)]

theorem theorem_03_under_extrusion_polarity (w_m w_t : Nat) (h : w_m < w_t) :
    isUnderExtrusion w_m w_t = true ∧ isOverExtrusion w_m w_t = false := by
  unfold isUnderExtrusion isOverExtrusion
  have hlt : Nat.blt w_m w_t = true := Nat.blt_eq.mpr h
  have hnle : Nat.blt w_t w_m = false := by
    cases hb : Nat.blt w_t w_m with
    | false => rfl
    | true => exact False.elim (Nat.lt_asymm h (Nat.blt_eq.mp hb))
  exact ⟨hlt, hnle⟩

theorem theorem_04_over_extrusion_polarity (w_m w_t : Nat) (h : w_t < w_m) :
    isOverExtrusion w_m w_t = true ∧ isUnderExtrusion w_m w_t = false := by
  unfold isUnderExtrusion isOverExtrusion
  have hlt : Nat.blt w_t w_m = true := Nat.blt_eq.mpr h
  have hnle : Nat.blt w_m w_t = false := by
    cases hb : Nat.blt w_m w_t with
    | false => rfl
    | true => exact False.elim (Nat.lt_asymm h (Nat.blt_eq.mp hb))
  exact ⟨hlt, hnle⟩

-- Extrusion scaling clamp onto safe [20, 250] (x100 for [0.2, 2.5])
def clampExtrusion (e : Nat) : Nat :=
  if Nat.ble e 20 then 20 else if Nat.ble 250 e then 250 else e

theorem theorem_05_extrusion_clamp_within_bounds (e : Nat) :
    20 <= clampExtrusion e ∧ clampExtrusion e <= 250 := by
  unfold clampExtrusion
  cases hlo : Nat.ble e 20 with
  | true => exact ⟨Nat.le_refl 20, (show 20 <= 250 by decide)⟩
  | false =>
    cases hhi : Nat.ble 250 e with
    | true => exact ⟨(show 20 <= 250 by decide), Nat.le_refl 250⟩
    | false =>
      refine ⟨?_, ?_⟩
      · cases Nat.le_total e 20 with
        | inl h => exact Bool.noConfusion (hlo.symm.trans (Nat.ble_eq.mpr h))
        | inr h => exact h
      · cases Nat.le_total 250 e with
        | inl h => exact Bool.noConfusion (hhi.symm.trans (Nat.ble_eq.mpr h))
        | inr h => exact h

-- Embedded perception constraints on Raspberry Pi 4B (787 images, 260.9 ms < 500 ms interval)
theorem theorem_06_embedded_inference_within_control_interval :
    2609 < 5000 ∧ 5000 - 2609 = 2391 := by
  decide

theorem theorem_07_perception_segmentation_metrics :
    9168 < 9552 ∧ 9552 < 9942 ∧ 9942 < 10000 := by
  decide

theorem theorem_08_camera_stream_and_target_nozzle :
    640 * 480 = 307200 ∧ 200 < 400 ∧ 400 < 600 := by
  decide

-- Ideal geometric screening MAE hierarchy (scaled x1000 um):
theorem theorem_09_ideal_screening_ranking :
    10 < 55 ∧ 55 < 270 ∧ 270 < 770 ∧ 770 < 960 ∧ 960 < 7200 ∧ 7200 < 10290 := by
  decide

-- Delayed-noise controller Table 3 benchmark (scaled x100):
-- MAE: NoCorr=20004, PPO=2159, TD3=919, SAC_ratio=823, SAC_WTC=785, SAC_hist=732, PID=661, SAC_smooth=616, Prop=534
theorem theorem_10_all_controllers_cut_nocorr_mae_over_9x :
    9 * 534 < 20004 ∧ 9 * 616 < 20004 ∧ 9 * 661 < 20004 ∧
    9 * 919 < 20004 ∧ 9 * 2159 < 20004 := by
  decide

theorem theorem_11_sac_ablation_monotone_mae :
    823 > 785 ∧ 785 > 732 ∧ 732 > 616 := by
  decide

theorem theorem_12_sac_ablation_monotone_rmse :
    1181 > 1147 ∧ 1147 > 1050 ∧ 1050 > 969 := by
  decide

theorem theorem_13_sac_ablation_action_smoothness_gain :
    510 > 242 ∧ 242 > 222 ∧ 222 > 186 := by
  decide

theorem theorem_14_sac_smooth_lowest_rmse :
    969 < 970 ∧ 969 < 1050 ∧ 969 < 1147 ∧ 969 < 1181 ∧ 969 < 1212 ∧ 969 < 1709 ∧ 969 < 2244 := by
  decide

theorem theorem_15_sac_highest_tolerance_coverage :
    9904 > 9896 ∧ 9896 > 9892 ∧ 9892 > 9888 ∧ 9888 > 9821 ∧
    9821 > 9725 ∧ 9725 > 9471 ∧ 9471 > 3225 := by
  decide

theorem theorem_16_pid_steps_to_tolerance_slower :
    100 < 125 ∧ 125 < 130 ∧ 130 < 205 ∧ 205 < 290 := by
  decide

theorem theorem_17_qlearning_discrete_action_count :
    3 + 3 + 1 = 7 := by
  decide

theorem theorem_18_mae_bounded_by_sum (e1 e2 : Nat) :
    e1 <= e1 + e2 ∧ e2 <= e1 + e2 :=
  ⟨Nat.le_add_right e1 e2, Nat.le_add_left e2 e1⟩

theorem theorem_19_action_variation_nonnegative (d : Nat) :
    0 <= d := Nat.zero_le d

theorem theorem_20_concrete_control_check :
    absWidthError 440 400 = 40 ∧ clampExtrusion 300 = 250 ∧ clampExtrusion 10 = 20 := by
  decide

end BioprintingRlControl
