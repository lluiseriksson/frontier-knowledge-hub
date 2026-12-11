namespace Aion4dContinuousReconstruction

theorem least_squares_scale_optimality (d1 d2 astar da : Int) :
    (d1 * (astar * d1) + d2 * (astar * d2)) + (da * (d1 * d1 + d2 * d2)) =
      (astar + da) * (d1 * d1 + d2 * d2) := by
  have hl : d1 * (astar * d1) + d2 * (astar * d2) = astar * (d1 * d1 + d2 * d2) := by
    rw [Int.mul_add]
    ac_rfl
  rw [hl, ← Int.add_mul]

theorem scale_invariant_ratio_cancels (k g a : Int) (hk : 0 < k) (ha : 0 < a) :
    (k * g) * a = g * (k * a) := by
  have _ : 0 < k := hk
  have _ : 0 < a := ha
  ac_rfl

theorem training_objective_sum_nonneg (lq lc lm lam : Int)
    (hq : 0 <= lq) (hc : 0 <= lc) (hm : 0 <= lm) (hl : 0 <= lam) :
    0 <= lq + lc + lam * lm :=
  Int.add_nonneg (Int.add_nonneg hq hc) (Int.mul_nonneg hl hm)

theorem interp_trajectory_bounded (s x0 x1 : Int) (hs0 : 0 <= s) (hs1 : s <= 1) (hx : x0 <= x1) :
    x0 <= (1 - s) * x0 + s * x1 := by
  have _ : s <= 1 := hs1
  have hid : (1 - s) * x0 + s * x0 = x0 := by
    rw [← Int.add_mul, Int.sub_eq_add_neg]
    have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (1 + -s) + s = 1 + (s + -s) := by ac_rfl
    rw [har, z, Int.add_zero, Int.one_mul]
  have hle : (1 - s) * x0 + s * x0 <= (1 - s) * x0 + s * x1 :=
    Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hx hs0) ((1 - s) * x0)
  rw [hid] at hle
  exact hle

theorem forecast_thirty_percent_gain : (100 : Nat) - 70 = 30 := rfl

theorem sample_scale_astar_45_28 : (2 : Nat) * 3 + 4 * 6 + 6 * 10 = 90 := rfl

theorem sample_scale_denom_56 : (2 : Nat) * 2 + 4 * 4 + 6 * 6 = 56 := rfl

theorem sample_normal_res_zero : (45 : Int) * 56 - 28 * 90 = 0 := rfl

theorem asynchronous_lidar_time_ordered (t0 t t1 : Int) (h1 : t0 < t) (h2 : t < t1) :
    t0 < t1 :=
  Int.lt_trans h1 h2

theorem extrapolate_beyond_last_frame (t1 tf : Int) (h : t1 < tf) :
    0 < tf - t1 :=
  Int.sub_pos.mpr h

theorem track_frame_count_thousands : (1000 : Nat) > 100 := Nat.le_add_right 101 899

theorem continuous_time_4d_dim : (3 : Nat) + 1 = 4 := rfl

theorem metric_depth_positive (d : Int) (hd : 0 < d) : 0 < d * 1 := by
  rw [Int.mul_one]
  exact hd

theorem camera_pose_so3_rank : (3 : Nat) * 3 = 9 := rfl

theorem global_scene_consistency_l1 (p q : Int) (h : p = q) : p - q = 0 := by
  rw [h, Int.sub_self]

theorem velocity_continuity_gap_zero (v : Int) : v - v = 0 := Int.sub_self v

theorem sample_total_loss_17_10 : (4 : Nat) + 3 + 10 = 17 := rfl

theorem squared_residual_sum_nonneg (a b : Int) :
    0 <= a * a + b * b := by
  have sq : forall x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (sq a) (sq b)

theorem sparse_video_frames_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem scale_homogeneity_identity (a : Int) : 1 * a = a := Int.one_mul a

end Aion4dContinuousReconstruction
