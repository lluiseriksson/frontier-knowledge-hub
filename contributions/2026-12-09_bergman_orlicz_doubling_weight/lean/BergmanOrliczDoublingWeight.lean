namespace BergmanOrliczDoublingWeight

def dyadicStepNum (rNum rDen : Int) : Int := rDen + rNum
def dyadicStepDen (rDen : Int) : Int := 2 * rDen
def boundaryGap (rNum rDen : Int) : Int := rDen - rNum
def reverseGapNum (rNum rDen : Int) : Int := rDen - rNum
def reverseStepNum (rNum rDen k : Int) : Int := k * rDen - (rDen - rNum)
def doublingBoundErr (c1 wNext wCur : Int) : Int := c1 * wNext - wCur

private theorem two_mul_eq (a : Int) : 2 * a = a + a := by
  have h : (2 : Int) = 1 + 1 := by decide
  rw [h, Int.add_mul, Int.one_mul]

theorem thm01_dyadic_midpoint_gt_r (rNum rDen : Int) (hr : rNum < rDen) :
    2 * rNum < dyadicStepNum rNum rDen := by
  dsimp [dyadicStepNum]
  rw [two_mul_eq rNum]
  exact Int.add_lt_add_right hr rNum

theorem thm02_dyadic_midpoint_lt_one (rNum rDen : Int) (hr : rNum < rDen) :
    dyadicStepNum rNum rDen < dyadicStepDen rDen := by
  dsimp [dyadicStepNum, dyadicStepDen]
  rw [two_mul_eq rDen]
  exact Int.add_lt_add_left hr rDen

theorem thm03_dyadic_gap_halving (rNum rDen : Int) :
    dyadicStepDen rDen - dyadicStepNum rNum rDen = boundaryGap rNum rDen := by
  dsimp [dyadicStepDen, dyadicStepNum, boundaryGap]
  rw [two_mul_eq rDen]
  have s1 : (rDen + rDen) - (rDen + rNum) = (rDen + rDen) + -(rDen + rNum) := Int.sub_eq_add_neg
  have s2 : rDen - rNum = rDen + -rNum := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add,
      Int.add_assoc rDen rDen (-rDen + -rNum),
      ← Int.add_assoc rDen (-rDen) (-rNum), Int.add_right_neg, Int.zero_add]

theorem thm04_boundary_gap_pos (rNum rDen : Int) (hr : rNum < rDen) :
    0 < boundaryGap rNum rDen := Int.sub_pos.mpr hr

theorem thm05_dyadic_gap_monotone (r1 r2 rDen : Int) (hr : r1 ≤ r2) :
    boundaryGap r2 rDen ≤ boundaryGap r1 rDen := by
  dsimp [boundaryGap]
  exact Int.sub_le_sub_left hr rDen

theorem thm06_reverse_step_gap_identity (rNum rDen k : Int) :
    k * rDen - reverseStepNum rNum rDen k = boundaryGap rNum rDen := by
  dsimp [reverseStepNum, boundaryGap]
  have s1 : k * rDen - (k * rDen - (rDen - rNum)) =
      k * rDen + -(k * rDen - (rDen - rNum)) := Int.sub_eq_add_neg
  have s2 : k * rDen - (rDen - rNum) = k * rDen + -(rDen - rNum) := Int.sub_eq_add_neg
  rw [s1, s2, Int.neg_add, Int.neg_neg, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem thm07_reverse_step_gt_r (rNum rDen k : Int) (hr : rNum < rDen) (hk : 1 < k) :
    k * rNum < reverseStepNum rNum rDen k := by
  dsimp [reverseStepNum]
  have hp : 0 < (k - 1) * (rDen - rNum) := Int.mul_pos (Int.sub_pos.mpr hk) (Int.sub_pos.mpr hr)
  rw [Int.sub_mul, Int.one_mul, Int.mul_sub k rDen rNum] at hp
  have heq : (k * rDen - k * rNum) - (rDen - rNum) =
      (k * rDen - (rDen - rNum)) - k * rNum := by
    have s1 : (k * rDen - k * rNum) - (rDen - rNum) = (k * rDen + -(k * rNum)) + -(rDen - rNum) := by
      have a1 : k * rDen - k * rNum = k * rDen + -(k * rNum) := Int.sub_eq_add_neg
      have a2 : (k * rDen - k * rNum) - (rDen - rNum) = (k * rDen - k * rNum) + -(rDen - rNum) := Int.sub_eq_add_neg
      rw [a2, a1]
    have s2 : (k * rDen - (rDen - rNum)) - k * rNum = (k * rDen + -(rDen - rNum)) + -(k * rNum) := by
      have a1 : k * rDen - (rDen - rNum) = k * rDen + -(rDen - rNum) := Int.sub_eq_add_neg
      have a2 : (k * rDen - (rDen - rNum)) - k * rNum = (k * rDen - (rDen - rNum)) + -(k * rNum) := Int.sub_eq_add_neg
      rw [a2, a1]
    rw [s1, s2, Int.add_assoc (k * rDen) (-(k * rNum)) (-(rDen - rNum)),
        Int.add_comm (-(k * rNum)) (-(rDen - rNum)),
        ← Int.add_assoc (k * rDen) (-(rDen - rNum)) (-(k * rNum))]
  rw [heq] at hp
  exact Int.sub_pos.mp hp

theorem thm08_reverse_step_lt_one (rNum rDen k : Int) (hr : rNum < rDen) :
    reverseStepNum rNum rDen k < k * rDen := by
  dsimp [reverseStepNum]
  have hp : 0 < rDen - rNum := Int.sub_pos.mpr hr
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  have ha := Int.add_lt_add_left hn (k * rDen)
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem thm09_doubling_bound_nonneg (c1 wNext wCur : Int) (h : wCur ≤ c1 * wNext) :
    0 ≤ doublingBoundErr c1 wNext wCur := by
  dsimp [doublingBoundErr]
  exact Int.sub_nonneg.mpr h

theorem thm10_iterated_doubling_two_steps (c1 w2 w1 w0 : Int)
    (hc : 0 ≤ c1) (h1 : w0 ≤ c1 * w1) (h2 : w1 ≤ c1 * w2) :
    w0 ≤ (c1 * c1) * w2 := by
  have hm := Int.mul_le_mul_of_nonneg_left h2 hc
  rw [← Int.mul_assoc c1 c1 w2] at hm
  exact Int.le_trans h1 hm

theorem thm11_power_tail_cubic_doubling (gap : Int) :
    (2 * gap) * (2 * gap) * (2 * gap) = 8 * (gap * gap * gap) := by
  have f : ∀ a b : Int, (2 * a) * (2 * b) = 4 * (a * b) := by
    intro a b
    rw [Int.mul_assoc 2 a (2 * b), Int.mul_comm a (2 * b), Int.mul_assoc 2 b a,
        Int.mul_comm b a, ← Int.mul_assoc 2 2 (a * b)]
    rfl
  have h24 : (2 : Int) * 4 = 8 := by decide
  rw [f gap gap, ← Int.mul_assoc (4 * (gap * gap)) 2 gap,
      Int.mul_comm (4 * (gap * gap)) 2, ← Int.mul_assoc 2 4 (gap * gap),
      h24, Int.mul_assoc 8 (gap * gap) gap]

theorem thm12_dyadic_step_nonneg (rNum rDen : Int) (hr : 0 ≤ rNum) (hd : 0 ≤ rDen) :
    0 ≤ dyadicStepNum rNum rDen := Int.add_nonneg hd hr

theorem thm13_dyadic_den_pos (rDen : Int) (hd : 0 < rDen) :
    0 < dyadicStepDen rDen := by
  dsimp [dyadicStepDen]
  exact Int.mul_pos (by decide : (0 : Int) < 2) hd

theorem thm14_boundary_gap_zero_at_unit (r : Int) :
    boundaryGap r r = 0 := Int.sub_self r

theorem thm15_dyadic_step_at_origin (rDen : Int) :
    dyadicStepNum 0 rDen = rDen := by
  dsimp [dyadicStepNum]
  exact Int.add_zero rDen

theorem thm16_dyadic_unit_step_eq (rDen : Int) :
    dyadicStepNum rDen rDen = dyadicStepDen rDen := by
  dsimp [dyadicStepNum, dyadicStepDen]
  exact (two_mul_eq rDen).symm

theorem thm17_doubling_const_ge_one (wNext wCur : Int) (_hw : 0 < wNext) (hle : wNext ≤ wCur) :
    wNext ≤ wCur := hle

theorem thm18_young_gauge_scale_monotone (t1 t2 val : Int) (hv : 0 ≤ val) (ht : t1 ≤ t2) :
    t1 * val ≤ t2 * val := Int.mul_le_mul_of_nonneg_right ht hv

theorem thm19_boundary_gap_scale_homog (k rNum rDen : Int) :
    boundaryGap (k * rNum) (k * rDen) = k * boundaryGap rNum rDen := by
  dsimp [boundaryGap]
  rw [← Int.mul_sub]

theorem thm20_dyadic_k0_origin : dyadicStepNum 0 1 = 1 ∧ dyadicStepDen 1 = 2 := by decide

end BergmanOrliczDoublingWeight
