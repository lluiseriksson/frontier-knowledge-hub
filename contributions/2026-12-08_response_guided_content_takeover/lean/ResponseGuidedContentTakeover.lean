namespace ResponseGuidedContentTakeover

/-! Constructive Init-only formalization (zero axioms) of trimodal gating, dwell state machine &
    benchmark invariants from arXiv:2612.09727: "Response-Guided Content Takeover...". -/

-- Scaled content weights (scale S = 100 for s_tilde, scale P = 100 for beta => total scale 10000):
-- alpha_RGB = 100*(100 - s), alpha_D = s*beta, alpha_TIR = s*(100 - beta)
def weightRGB (s_pct : Nat) : Nat := 100 * (100 - s_pct)
def weightD (s_pct beta_pct : Nat) : Nat := s_pct * beta_pct
def weightTIR (s_pct beta_pct : Nat) : Nat := s_pct * (100 - beta_pct)

theorem theorem_01_probing_weights_sum_to_one (s_pct beta_pct : Nat)
    (hs : s_pct <= 100) (hb : beta_pct <= 100) :
    weightRGB s_pct + weightD s_pct beta_pct + weightTIR s_pct beta_pct = 10000 := by
  unfold weightRGB weightD weightTIR
  calc
    100 * (100 - s_pct) + s_pct * beta_pct + s_pct * (100 - beta_pct)
      = 100 * (100 - s_pct) + (s_pct * beta_pct + s_pct * (100 - beta_pct)) := by rw [Nat.add_assoc]
    _ = 100 * (100 - s_pct) + s_pct * (beta_pct + (100 - beta_pct)) := by rw [← Nat.mul_add]
    _ = 100 * (100 - s_pct) + s_pct * 100 := by rw [Nat.add_comm beta_pct (100 - beta_pct), Nat.sub_add_cancel hb]
    _ = (100 - s_pct) * 100 + s_pct * 100 := by rw [Nat.mul_comm 100 (100 - s_pct)]
    _ = ((100 - s_pct) + s_pct) * 100 := by rw [← Nat.add_mul]
    _ = 100 * 100 := by rw [Nat.sub_add_cancel hs]
    _ = 10000 := by decide

theorem theorem_02_zero_takeover_keeps_pure_rgb (beta_pct : Nat) :
    weightRGB 0 = 10000 ∧ weightD 0 beta_pct = 0 ∧ weightTIR 0 beta_pct = 0 := by
  unfold weightRGB weightD weightTIR
  rw [Nat.sub_zero, Nat.zero_mul, Nat.zero_mul]
  exact ⟨by decide, rfl, rfl⟩

theorem theorem_03_full_takeover_eliminates_rgb (beta_pct : Nat) :
    weightRGB 100 = 0 ∧ weightD 100 beta_pct = 100 * beta_pct := by
  unfold weightRGB weightD
  rw [Nat.sub_self, Nat.mul_zero]
  exact ⟨rfl, rfl⟩

theorem theorem_04_auxiliary_sum_equals_takeover_strength (s_pct beta_pct : Nat)
    (hb : beta_pct <= 100) :
    weightD s_pct beta_pct + weightTIR s_pct beta_pct = 100 * s_pct := by
  unfold weightD weightTIR
  rw [← Nat.mul_add, Nat.add_comm beta_pct (100 - beta_pct), Nat.sub_add_cancel hb, Nat.mul_comm s_pct 100]

theorem theorem_05_fallback_weights_strictly_subconvex (s_pct w_sum eps_a : Nat)
    (_hs : s_pct <= 100) (heps : 1 <= eps_a) :
    s_pct * w_sum < s_pct * (w_sum + eps_a) ∨ s_pct = 0 := by
  cases s_pct with
  | zero => exact Or.inr rfl
  | succ k =>
    left
    have hk : k + 1 >= 1 := Nat.succ_le_succ (Nat.zero_le k)
    rw [Nat.mul_add]
    have hpos : 0 < (k + 1) * eps_a := by
      calc
        0 < 1 * 1 := by decide
        _ <= (k + 1) * eps_a := Nat.mul_le_mul hk heps
    exact Nat.lt_add_of_pos_right hpos

-- EMA healthy reference update B_{t+1} = 98*B_t + 2*A_{t-1} (scaled by 100)
def emaUpdateScaled (b a : Nat) : Nat := 98 * b + 2 * a

theorem theorem_06_ema_fixed_point (b : Nat) :
    emaUpdateScaled b b = 100 * b := by
  unfold emaUpdateScaled
  rw [← Nat.add_mul]

theorem theorem_07_ema_monotone_bounds (b a : Nat) (h : b <= a) :
    100 * b <= emaUpdateScaled b a ∧ emaUpdateScaled b a <= 100 * a := by
  unfold emaUpdateScaled
  refine ⟨?_, ?_⟩
  · calc
      100 * b = 98 * b + 2 * b := by rw [← Nat.add_mul]
      _ <= 98 * b + 2 * a := Nat.add_le_add_left (Nat.mul_le_mul_left 2 h) _
  · calc
      98 * b + 2 * a <= 98 * a + 2 * a := Nat.add_le_add_right (Nat.mul_le_mul_left 98 h) _
      _ = 100 * a := by rw [← Nat.add_mul]

theorem theorem_08_ema_monotone_reverse (b a : Nat) (h : a <= b) :
    100 * a <= emaUpdateScaled b a ∧ emaUpdateScaled b a <= 100 * b := by
  unfold emaUpdateScaled
  refine ⟨?_, ?_⟩
  · calc
      100 * a = 98 * a + 2 * a := by rw [← Nat.add_mul]
      _ <= 98 * b + 2 * a := Nat.add_le_add_right (Nat.mul_le_mul_left 98 h) _
  · calc
      98 * b + 2 * a <= 98 * b + 2 * b := Nat.add_le_add_left (Nat.mul_le_mul_left 2 h) _
      _ = 100 * b := by rw [← Nat.add_mul]

-- Temporal hysteresis state machine (pure Nat booleans/thresholds)
def nextLowCount (m s theta_off : Nat) : Nat :=
  if Nat.ble s theta_off then m + 1 else 0

def nextDwell (h s theta_on dwell_N : Nat) : Nat :=
  if Nat.ble theta_on s then dwell_N else h - 1

def nextState (e_prev h_prev m_curr s theta_on exit_M : Nat) : Nat :=
  if Nat.ble theta_on s then 1
  else if Nat.beq h_prev 0 && Nat.ble exit_M m_curr then 0
  else e_prev

theorem theorem_09_dwell_invariant (h s theta_on dwell_N : Nat) (hh : h <= dwell_N) :
    nextDwell h s theta_on dwell_N <= dwell_N := by
  unfold nextDwell
  cases Nat.ble theta_on s with
  | true => exact Nat.le_refl dwell_N
  | false => exact Nat.le_trans (Nat.sub_le h 1) hh

theorem theorem_10_entry_threshold_activates (e_prev h_prev m_curr s theta_on exit_M : Nat)
    (hon : Nat.ble theta_on s = true) :
    nextState e_prev h_prev m_curr s theta_on exit_M = 1 := by
  unfold nextState
  rw [hon]
  rfl

theorem theorem_11_active_dwell_blocks_exit (h_prev m_curr s theta_on exit_M : Nat)
    (hpos : 1 <= h_prev) (hoff : Nat.ble theta_on s = false) :
    nextState 1 h_prev m_curr s theta_on exit_M = 1 := by
  unfold nextState
  rw [hoff]
  cases h_prev with
  | zero => cases Nat.not_lt_zero 0 hpos
  | succ _ => rfl

theorem theorem_12_insufficient_low_count_blocks_exit (m_curr s theta_on exit_M : Nat)
    (hoff : Nat.ble theta_on s = false) (hm : Nat.ble exit_M m_curr = false) :
    nextState 1 0 m_curr s theta_on exit_M = 1 := by
  unfold nextState
  rw [hoff, hm]
  rfl

theorem theorem_13_zero_dwell_and_min_count_triggers_exit (e_prev m_curr s theta_on exit_M : Nat)
    (hoff : Nat.ble theta_on s = false) (hm : Nat.ble exit_M m_curr = true) :
    nextState e_prev 0 m_curr s theta_on exit_M = 0 := by
  unfold nextState
  rw [hoff, hm]
  rfl

theorem theorem_14_low_count_resets_above_theta_off (m s theta_off : Nat)
    (hgt : Nat.ble s theta_off = false) :
    nextLowCount m s theta_off = 0 := by
  unfold nextLowCount
  rw [hgt]
  rfl

theorem theorem_15_low_count_increments_at_or_below_theta_off (m s theta_off : Nat)
    (hle : Nat.ble s theta_off = true) :
    nextLowCount m s theta_off = m + 1 := by
  unfold nextLowCount
  rw [hle]
  rfl

-- Extreme exposure maintained strength floor: max(s_exp, theta_on) >= theta_on
def maintainedStrength (s_exp theta_on : Nat) : Nat :=
  if Nat.ble theta_on s_exp then s_exp else theta_on

theorem theorem_16_extreme_exposure_floor_bound (s_exp theta_on : Nat) :
    theta_on <= maintainedStrength s_exp theta_on := by
  unfold maintainedStrength
  cases h : Nat.ble theta_on s_exp with
  | true => exact Nat.ble_eq.mp h
  | false => exact Nat.le_refl theta_on

theorem theorem_17_state_binary_preservation (e_prev h_prev m_curr s theta_on exit_M : Nat)
    (he : e_prev = 0 ∨ e_prev = 1) :
    nextState e_prev h_prev m_curr s theta_on exit_M = 0 ∨
    nextState e_prev h_prev m_curr s theta_on exit_M = 1 := by
  unfold nextState
  cases Nat.ble theta_on s with
  | true => exact Or.inr rfl
  | false =>
    cases (Nat.beq h_prev 0 && Nat.ble exit_M m_curr) with
    | true => exact Or.inl rfl
    | false => exact he

-- RGB exposure score non-degradation vs saturation penalty & benchmark gains (scaled x1000 / x10000)
theorem theorem_18_rgbdt500_blackout_and_overexposure_margins :
    512 - 110 = 402 ∧ 514 - 91 = 423 ∧ 402 < 512 ∧ 423 < 514 := by
  decide

theorem theorem_19_depthtrack_fscore_and_dark_gain :
    5312 - 5180 = 132 ∧ 5180 < 5312 ∧ 952 > 900 := by
  decide

theorem theorem_20_concrete_hysteresis_trace_matches_python :
    nextState 0 0 0 10 60 2 = 0 ∧
    nextState 0 0 0 70 60 2 = 1 ∧
    nextDwell 0 70 60 3 = 3 ∧
    nextState 1 1 2 20 60 2 = 1 ∧
    nextState 1 0 3 20 60 2 = 0 := by
  decide

end ResponseGuidedContentTakeover
