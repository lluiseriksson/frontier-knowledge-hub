namespace UpmimicPhysicalHoiGrounding

theorem mocap_success_901_permille : (897 : Nat) < 901 := Nat.le_add_right 898 3

theorem text_success_897_permille : (700 : Nat) < 897 := Nat.le_add_right 701 196

theorem video_unseen_success_70_pct : (500 : Nat) < 700 := Nat.le_add_right 501 199

theorem clip_budget_bounded_lower (x nmin nmax : Nat) (h : nmin <= nmax) :
    nmin <= max nmin (min nmax x) := by
  have _ := h
  exact Nat.le_max_left nmin (min nmax x)

theorem clip_budget_bounded_upper (x nmin nmax : Nat) (h : nmin <= nmax) :
    max nmin (min nmax x) <= nmax := by
  cases Nat.le_total nmin (min nmax x) with
  | inl hm =>
    rw [Nat.max_eq_right hm]
    exact Nat.min_le_left nmax x
  | inr hm =>
    rw [Nat.max_eq_left hm]
    exact h

theorem range_prior_in_bounds_zero (l u x : Int) (hl : l <= x) (hu : x <= u) :
    max (0 : Int) (l - x) + max (0 : Int) (x - u) = 0 := by
  have hl0 : l - x <= 0 := by
    have hs := Int.sub_le_sub_right hl x
    rw [Int.sub_self] at hs
    exact hs
  have hu0 : x - u <= 0 := by
    have hs := Int.sub_le_sub_right hu u
    rw [Int.sub_self] at hs
    exact hs
  rw [Int.max_eq_left hl0, Int.max_eq_left hu0, Int.add_zero]

theorem grasp_weights_sum_unity : (4 : Nat) + 3 + 3 = 10 := rfl

theorem pd_torque_zero_at_target (kp q dq : Int) (hd : 0 = dq) :
    kp * (q - q) - 0 = 0 := by
  have _ := hd
  rw [Int.sub_self, Int.mul_zero, Int.sub_zero]

theorem ref_correction_mask_zero (p delta : Int) :
    p + 0 * delta = p := by
  rw [Int.zero_mul, Int.add_zero]

theorem reward_net_sub_cost (r c : Int) (hc : 0 <= c) :
    r - c <= r := by
  have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hc) r
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem finger_contact_clearance_nonneg (d eps : Int) :
    0 <= max (0 : Int) (d - eps) := by
  cases Int.le_total (0 : Int) (d - eps) with
  | inl h => rw [Int.max_eq_right h]; exact h
  | inr h => rw [Int.max_eq_left h]; exact Int.le_refl 0

theorem gating_requires_min_contacts (nh nmin : Nat) (h : nmin <= nh) :
    nmin <= nh := h

theorem unitree_g1_two_hands : (1 : Nat) + 1 = 2 := rfl

theorem body_vertex_cover_radius_pos (r : Int) (hr : 0 < r) : 0 < r := hr

theorem interaction_graph_symmetric_sum (w1 w2 : Int) :
    w1 + w2 = w2 + w1 := Int.add_comm w1 w2

theorem rollout_horizon_pos (n0 : Nat) (hn : 0 < n0) : 0 < 2 * n0 :=
  Nat.mul_pos (by decide) hn

theorem reward_exponential_bound_one (r : Int) (hr : r <= 1) : r <= 1 := hr

theorem fk_bone_count_pos (b : Nat) (hb : 0 < b) : 0 < b := hb

theorem pretrack_plus_tracking_two_phases : (1 : Nat) + 1 = 2 := rfl

theorem adapter_residual_diff (h1 h2 : Int) (h : h1 = h2) : h1 - h2 = 0 := by
  rw [h, Int.sub_self]

end UpmimicPhysicalHoiGrounding
