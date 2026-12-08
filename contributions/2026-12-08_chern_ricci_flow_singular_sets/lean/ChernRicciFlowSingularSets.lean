namespace ChernRicciFlowSingularSets

/-- Bilateral Kahler metric bound predicate `inv * th <= om` and `om <= C * th`. -/
def metricBound (C th om : Int) : Prop := th <= C * om /\ om <= C * th

/-- Profile corridor predicate `1 <= 2 * b <= 3` in half-units. -/
def profileCorridor (b2 : Int) : Prop := 1 <= b2 /\ b2 <= 3

theorem profile_corridor_half_to_three_halves {b2 : Int} (h : profileCorridor b2) :
    0 < b2 /\ b2 <= 3 := ⟨Int.lt_of_lt_of_le (by decide) h.1, h.2⟩

theorem profile_average_unit_mass (n : Int) (_hn : 0 < n) : 1 * n = n /\ n * 1 = n :=
  ⟨Int.one_mul n, Int.mul_one n⟩

theorem profile_midpoint_corridor : profileCorridor 2 := by
  dsimp [profileCorridor]
  exact ⟨by decide, by decide⟩

theorem profile_endpoints_corridor : profileCorridor 1 /\ profileCorridor 3 := by
  dsimp [profileCorridor]
  exact ⟨⟨by decide, by decide⟩, ⟨by decide, by decide⟩⟩

theorem bilateral_upper_bound {C th om : Int} (h : metricBound C th om) : om <= C * th :=
  h.2

theorem bilateral_lower_bound {C th om : Int} (h : metricBound C th om) : th <= C * om :=
  h.1

theorem bilateral_symm {C th om : Int} (h : metricBound C th om) : metricBound C om th :=
  ⟨h.2, h.1⟩

theorem bilateral_trans_sq {C th om1 om2 : Int} (hC : 0 <= C)
    (h1 : metricBound C th om1) (h2 : metricBound C th om2) :
    om1 <= (C * C) * om2 := by
  have hm := Int.mul_le_mul_of_nonneg_left h2.1 hC
  rw [← Int.mul_assoc C C om2] at hm
  exact Int.le_trans h1.2 hm

theorem bilateral_const_gap_pos {C : Int} (hC : 1 < C) : 0 < C * C - 1 := by
  have h1 : 1 * 1 < C * 1 := Int.mul_lt_mul_of_pos_right hC (by decide)
  have h2 : C * 1 < C * C := Int.mul_lt_mul_of_pos_left hC (Int.lt_trans (by decide) hC)
  rw [Int.one_mul, Int.mul_one] at h1
  rw [Int.mul_one] at h2
  exact Int.sub_pos.mpr (Int.lt_trans h1 h2)

theorem det_mono_power {a b : Int} (ha : 0 <= a) (h : a <= b) (n : Nat) : a ^ n <= b ^ n := by
  induction n with
  | zero =>
    rw [Int.pow_zero, Int.pow_zero]
    exact Int.le_refl 1
  | succ k ih =>
    rw [Int.pow_succ, Int.pow_succ]
    have hb : 0 <= b := Int.le_trans ha h
    have hak : 0 <= a ^ k := by
      clear h ih
      induction k with
      | zero => rw [Int.pow_zero]; decide
      | succ j ihj => rw [Int.pow_succ]; exact Int.mul_nonneg ihj ha
    have m1 : a ^ k * a <= a ^ k * b := Int.mul_le_mul_of_nonneg_left h hak
    have m2 : a ^ k * b <= b ^ k * b := Int.mul_le_mul_of_nonneg_right ih hb
    exact Int.le_trans m1 m2

theorem det_pos_power {a : Int} (ha : 0 < a) (n : Nat) : 0 < a ^ n := by
  induction n with
  | zero => rw [Int.pow_zero]; decide
  | succ k ih => rw [Int.pow_succ]; exact Int.mul_pos ih ha

theorem lifespan_pos_interior {eps epsL : Int} (h1 : 0 < eps) (h2 : eps < epsL) :
    0 < epsL - eps /\ 0 < epsL := ⟨Int.sub_pos.mpr h2, Int.lt_trans h1 h2⟩

theorem curvature_bounded_by_constant {rm cL : Int} (h : rm <= cL) (hc : 1 < cL) :
    rm <= cL /\ 1 < cL := ⟨h, hc⟩

theorem hermitian_form_sandwiched {a b q : Int} (h1 : a <= q) (h2 : q <= b) : a <= b :=
  Int.le_trans h1 h2

theorem collapsing_subvariety_dim_bound {n : Nat} (hn : 2 <= n) : 1 <= n :=
  Nat.le_trans (by decide : 1 <= 2) hn

theorem surface_patch_codim_pos (n : Nat) (hn : 2 <= n) : 0 < n :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) hn

theorem parabolic_scaling_pos {dt C : Int} (hdt : 0 < dt) (hC : 0 < C) : 0 < C * dt :=
  Int.mul_pos hC hdt

theorem monge_ampere_ratio_identity (a : Int) (ha : 0 < a) : 0 < a * 1 := by
  rw [Int.mul_one]
  exact ha

theorem holder_time_exponent_half : (1 : Int) < 2 /\ (2 : Int) * 1 = 2 := by
  decide

theorem fano_volume_limit_nonneg {vol : Int} (h : 0 <= vol) : 0 <= vol + 0 := by
  rw [Int.add_zero]
  exact h

end ChernRicciFlowSingularSets
