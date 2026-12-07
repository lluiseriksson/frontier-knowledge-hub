namespace PandoraBoxDisappearingHalf

def countingInvExpectNum (n xNum xDen : Nat) : Nat :=
  xDen + n * (xDen - xNum)

def reservationScaleNum (p h c : Nat) : Nat :=
  p * h - c

def weightedStepBound (wOne wTwo : Nat) : Nat :=
  wOne + wTwo

theorem counting_n0 (xNum xDen : Nat) :
    countingInvExpectNum 0 xNum xDen = xDen := by
  unfold countingInvExpectNum
  rw [Nat.zero_mul, Nat.add_zero]

theorem counting_x1_no_removal (n d : Nat) :
    countingInvExpectNum n d d = d := by
  unfold countingInvExpectNum
  rw [Nat.sub_self, Nat.mul_zero, Nat.add_zero]

theorem counting_monotone_n (n xNum xDen : Nat) :
    countingInvExpectNum n xNum xDen <= countingInvExpectNum (n + 1) xNum xDen := by
  unfold countingInvExpectNum
  apply Nat.add_le_add_left
  exact Nat.mul_le_mul_right (xDen - xNum) (Nat.le_succ n)

theorem counting_step_diff (n xNum xDen : Nat) :
    countingInvExpectNum (n + 1) xNum xDen =
      countingInvExpectNum n xNum xDen + (xDen - xNum) := by
  unfold countingInvExpectNum
  rw [Nat.add_mul, Nat.one_mul, Nat.add_assoc]

theorem half_gap_clear (t : Nat) :
    t <= 2 * t := by
  have h : 1 * t <= 2 * t := Nat.mul_le_mul_right t (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem convex_combination_half (t w : Nat) (ht : w = t) (pNum pDen : Nat) (hp : pNum <= pDen) :
    t * pNum + w * (pDen - pNum) = t * pDen := by
  rw [ht, ← Nat.mul_add, Nat.add_sub_of_le hp]

theorem weighted_sum_symm (a b : Nat) :
    weightedStepBound a b = weightedStepBound b a := by
  unfold weightedStepBound
  exact Nat.add_comm a b

theorem weighted_sum_mono_left (a b c : Nat) (h : a <= b) :
    weightedStepBound a c <= weightedStepBound b c := by
  unfold weightedStepBound
  exact Nat.add_le_add_right h c

theorem weighted_sum_mono_right (a b c : Nat) (h : b <= c) :
    weightedStepBound a b <= weightedStepBound a c := by
  unfold weightedStepBound
  exact Nat.add_le_add_left h a

theorem threshold_cap_le_when_above (t y : Int) (h : t <= y) :
    y <= t + (y - t) := by
  have _ := h
  rw [Int.add_comm t (y - t), Int.sub_add_cancel y t]
  exact Int.le_refl y

theorem reservation_zero_cost (p h : Nat) :
    reservationScaleNum p h 0 = p * h := rfl

theorem reservation_exact_break_even (c : Nat) :
    reservationScaleNum 1 c c = 0 := by
  unfold reservationScaleNum
  rw [Nat.one_mul, Nat.sub_self]

theorem survival_step_bound_one (a b : Nat) :
    a + b >= a := Nat.le_add_right a b

theorem survival_step_bound_two (a b : Nat) :
    a + b >= b := Nat.le_add_left b a

theorem two_box_opt_vs_alg_denom (epsNum epsDen : Nat) :
    2 * (epsDen + 2 * epsNum) * (epsDen + epsNum) >= (2 * epsDen + epsNum) * (epsDen + epsNum) := by
  apply Nat.mul_le_mul_right
  have h1 : 2 * (epsDen + 2 * epsNum) = 2 * epsDen + 4 * epsNum := by
    rw [Nat.mul_add, ← Nat.mul_assoc]
  rw [h1]
  apply Nat.add_le_add_left
  exact Nat.mul_le_mul_right epsNum (by decide : 1 <= 4) |> fun h => by rwa [Nat.one_mul] at h

theorem prob_complement_sum (p d : Nat) (h : p <= d) :
    p + (d - p) = d := Nat.add_sub_of_le h

theorem sample_counting_n4_half :
    countingInvExpectNum 4 1 2 = 6 := by decide

theorem sample_counting_n6_two_thirds :
    countingInvExpectNum 6 2 3 = 9 := by decide

theorem threshold_one_half_tight_sample :
    2 * 1 <= 2 := by decide

theorem removal_lifetime_monotone (xNum xDen : Nat) (h : xNum <= xDen) :
    xNum * xNum <= xNum * xDen :=
  Nat.mul_le_mul_left xNum h

end PandoraBoxDisappearingHalf
