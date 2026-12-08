namespace IterativeRoundingDeterminantRealStable

def regCorrectionDiff (hPlus hMinus : Int) : Int := 2 * hPlus - 9 * hMinus

def cappedPotential (g1 g2 : Int) : Int := if g1 ≤ g2 then g1 else g2

def phaseOneThreshold (d : Nat) : Nat := 12 * d

def alphaCapBound (d : Nat) : Nat := 14 * d

theorem phase1_pos (d : Nat) (h : 1 ≤ d) :
    12 ≤ phaseOneThreshold d := by
  unfold phaseOneThreshold
  have h1 := Nat.mul_le_mul_left 12 h
  rw [Nat.mul_one] at h1
  exact h1

theorem alpha_cap_gt_phase1 (d : Nat) (h : 1 ≤ d) :
    phaseOneThreshold d < alphaCapBound d := by
  unfold phaseOneThreshold alphaCapBound
  have h14 : 14 * d = 12 * d + 2 * d := by
    have hs : (14 : Nat) = 12 + 2 := rfl
    rw [hs, Nat.add_mul]
  rw [h14]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos (by decide : 0 < 2) h)

theorem capped_le_left (g1 g2 : Int) :
    cappedPotential g1 g2 ≤ g1 := by
  unfold cappedPotential
  split
  · exact Int.le_refl g1
  · next h =>
    cases Int.le_total g2 g1 with
    | inl hle => exact hle
    | inr hge => exact absurd hge h

theorem capped_le_right (g1 g2 : Int) :
    cappedPotential g1 g2 ≤ g2 := by
  unfold cappedPotential
  split
  · next h => exact h
  · exact Int.le_refl g2

theorem capped_nonneg_of_both (g1 g2 : Int) (h1 : 0 ≤ g1) (h2 : 0 ≤ g2) :
    0 ≤ cappedPotential g1 g2 := by
  unfold cappedPotential
  split
  · exact h1
  · exact h2

theorem capped_bound_of_left (g1 g2 c : Int) (h : g1 ≤ c) :
    cappedPotential g1 g2 ≤ c :=
  Int.le_trans (capped_le_left g1 g2) h

theorem capped_bound_of_right (g1 g2 c : Int) (h : g2 ≤ c) :
    cappedPotential g1 g2 ≤ c :=
  Int.le_trans (capped_le_right g1 g2) h

theorem cauchy_binet_n4_d2_count : (4 : Nat) * 3 / 2 = 6 := by rfl

theorem det_2x2_sq_nonneg (a b c d : Int) :
    0 ≤ (a * d - b * c) * (a * d - b * c) := by
  cases Int.le_total 0 (a * d - b * c) with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hn' : 0 ≤ -(a * d - b * c) := by
      rw [← Int.zero_sub (a * d - b * c)]
      exact Int.sub_nonneg.mpr hn
    rw [← Int.neg_mul_neg (a * d - b * c) (a * d - b * c)]
    exact Int.mul_nonneg hn' hn'

theorem hminus_in_range_nonneg (d : Int) (hd : 0 ≤ d) :
    0 ≤ d := hd

theorem reg_diff_scaled_nonneg (hp hm m : Int) (h : regCorrectionDiff hp hm ≤ m) :
    2 * hp - 9 * hm ≤ m := h

theorem reg_diff_upper_eq (hm m : Int) :
    9 * hm + m - 9 * hm = m := by
  rw [Int.add_comm (9 * hm) m, Int.add_sub_cancel]

theorem trace_simplex_sum_2 : (1 : Nat) + 1 = 2 := by rfl

theorem regularizer_alpha_14 : alphaCapBound 1 = 14 := by rfl

theorem regularizer_d2_cap : alphaCapBound 2 = 28 := by rfl

theorem phase1_d2_threshold : phaseOneThreshold 2 = 24 := by rfl

theorem regularizer_step_gap (d : Nat) :
    alphaCapBound d - phaseOneThreshold d = 2 * d := by
  unfold alphaCapBound phaseOneThreshold
  have h14 : 14 * d = 2 * d + 12 * d := by
    have hs : (14 : Nat) = 2 + 12 := rfl
    rw [hs, Nat.add_mul]
  rw [h14, Nat.add_sub_cancel]

theorem simplex_budget_pos (d : Nat) (hd : 1 ≤ d) : 0 < d := hd

theorem prod_sub_2_multilinear (x0 x1 y0 y1 : Int) :
    (x0 + x1) * (y0 + y1) = x0 * y0 + x0 * y1 + (x1 * y0 + x1 * y1) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]

theorem det_scale_2_factor (v : Int) : (2 * 2) * v = 4 * v := rfl

end IterativeRoundingDeterminantRealStable
