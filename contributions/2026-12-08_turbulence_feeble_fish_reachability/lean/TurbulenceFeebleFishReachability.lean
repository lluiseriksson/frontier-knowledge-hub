namespace TurbulenceFeebleFishReachability

/-- Moving-hyperplane barrier slack `xDotE + t - b`. -/
def barrierSlack (xDotE t b : Int) : Int := xDotE + t - b

/-- Enhancement reciprocal condition `1 + kappa <= r`. -/
def enhancedRatio (r kap : Int) : Int := r - (1 + kap)

theorem barrier_invariant_nonneg {xDotE t b : Int} (h : b <= xDotE + t) :
    0 <= barrierSlack xDotE t b := by
  dsimp [barrierSlack]
  exact Int.sub_nonneg.mpr h

theorem barrier_nondecreasing_step {x0 x1 t0 t1 u dt b : Int}
    (hx : x0 + u * dt <= x1) (ht : t1 = t0 + dt) (hvel : -dt <= u * dt)
    (h0 : b <= x0 + t0) : b <= x1 + t1 := by
  rw [ht]
  have h1 : x0 + u * dt + (t0 + dt) <= x1 + (t0 + dt) := Int.add_le_add_right hx (t0 + dt)
  have h2 : x0 + (-dt) + (t0 + dt) <= x0 + u * dt + (t0 + dt) :=
    Int.add_le_add_right (Int.add_le_add_left hvel x0) (t0 + dt)
  have hcancel : x0 + (-dt) + (t0 + dt) = x0 + t0 := by
    rw [Int.add_assoc x0 (-dt) (t0 + dt), Int.add_comm t0 dt]
    rw [← Int.add_assoc (-dt) dt t0, Int.add_left_neg, Int.zero_add]
  rw [hcancel] at h2
  exact Int.le_trans h0 (Int.le_trans h2 h1)

theorem enhancement_cross_bound {r kap : Int} (hr : 0 < r) (hk : 0 < kap) (h : 1 + kap <= r) :
    1 < r /\ 0 <= enhancedRatio r kap := by
  have _ := hr
  dsimp [enhancedRatio]
  have h1 : 1 < 1 + kap := by
    have ha := Int.add_lt_add_left hk 1
    rw [Int.add_zero] at ha
    exact ha
  exact ⟨Int.lt_of_lt_of_le h1 h, Int.sub_nonneg.mpr h⟩

theorem mean_zero_shear_cancel (v : Int) : v + (-v) = 0 := Int.add_right_neg v

theorem shear_boost_strict {v u : Int} (hv : 0 < v) : u < u + v := by
  have h := Int.add_lt_add_left hv u
  rw [Int.add_zero] at h
  exact h

theorem hamilton_enhancement_gap {hP absP : Int} (h : absP < hP) : 0 < hP - absP :=
  Int.sub_pos.mpr h

theorem normal_flux_floor_pos {c area : Int} (hc : 0 < c) (ha : 0 < area) : 0 < c * area :=
  Int.mul_pos hc ha

theorem lip_regularity_bound_nonneg {lam d : Int} (hl : 0 <= lam) (hd : 0 <= d) :
    0 <= lam * d := Int.mul_nonneg hl hd

theorem unit_speed_swim_bound {u : Int} (h : u * u <= 1) (hx : 0 <= u * u) :
    0 <= 1 - u * u /\ 0 <= u * u := ⟨Int.sub_nonneg.mpr h, hx⟩

theorem periodic_cell_scale_pos (L : Int) (hL : 0 < L) : 0 < L * L :=
  Int.mul_pos hL hL

theorem reachability_time_horizon_monotone {t1 t2 r : Int} (ht : t1 <= t2) (hr : 0 <= r) :
    r * t1 <= r * t2 := Int.mul_le_mul_of_nonneg_left ht hr

theorem uniform_kappa_margin_pos {kap : Int} (hk : 0 < kap) : 1 < 1 + kap := by
  have h := Int.add_lt_add_left hk 1
  rw [Int.add_zero] at h
  exact h

theorem correction_bound_sandwiched {z m : Int} (h1 : -m <= z) (h2 : z <= m) (hm : 0 <= m) :
    0 <= z + m /\ z <= m := by
  have _ := hm
  have ha := Int.add_le_add_right h1 m
  rw [Int.add_left_neg] at ha
  exact ⟨ha, h2⟩

theorem steady_current_velocity_cap {v M : Int} (h : v <= M) (hM : 0 <= M) :
    0 <= M - v /\ 0 <= M := ⟨Int.sub_nonneg.mpr h, hM⟩

theorem no_enhancement_isotropic_eq (r : Int) (h : r = 1) : r - 1 = 0 := by
  rw [h, Int.sub_self]

theorem hyperplane_drift_vanishes_at_front (v : Int) (h : v = 0) : v * 1 = 0 := by
  rw [h, Int.zero_mul]

theorem optimal_control_norm_nonneg (vx vy : Int) : 0 <= vx * vx + vy * vy := by
  have sq : forall w : Int, 0 <= w * w := by
    intro w
    cases Int.le_total 0 w with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -w := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (sq vx) (sq vy)

theorem euclidean_dim_ge_two (n : Nat) (h : 2 <= n) : 1 < n := h

theorem feeble_fish_ratio_under_one {c r : Int} (hc : 0 <= c) (hr : c < r) :
    0 < r - c /\ 0 <= c := ⟨Int.sub_pos.mpr hr, hc⟩

theorem sublinear_drift_defect_nonneg {del : Int} (h : 0 <= del) : 0 <= del + del :=
  Int.add_nonneg h h

end TurbulenceFeebleFishReachability
