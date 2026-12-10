-- SecantSpreadsD4.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09891

namespace SecantSpreadsD4

def polarDim (d : Int) : Int := 4 - d

def incidenceDoubleCount (nLines lineSz : Int) : Int := nLines * lineSz

def secantPairs (m : Int) : Int := m * (m - 1)

def orthDiagDot (a b : Int) : Int := (a + b) * (a - b)

def bisecantCovGap (n s : Int) : Int := n - 2 * s

theorem f3_plane_incidences : incidenceDoubleCount 12 3 = incidenceDoubleCount 9 4 := rfl

theorem d4_spread_coverage : bisecantCovGap 12 6 = 0 := rfl

theorem polarDim_midpoint : polarDim 2 = 2 := rfl

theorem polarDim_full : polarDim 4 = 0 := rfl

theorem polarDim_point : polarDim 0 = 4 := rfl

theorem polarDim_complement_sum (d : Int) :
    d + polarDim d = 4 := by
  dsimp [polarDim]
  rw [Int.sub_eq_add_neg, ← Int.add_assoc, Int.add_comm d 4, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem polarDim_involutive (d : Int) :
    polarDim (polarDim d) = d := by
  dsimp [polarDim]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : 4 + (-4 + d) = (4 + -4) + d := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem polarDim_antitone (d1 d2 : Int) (h : d1 <= d2) :
    polarDim d2 <= polarDim d1 := by
  dsimp [polarDim]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) 4

theorem polarDim_nonneg (d : Int) (hd : d <= 4) :
    0 <= polarDim d := by
  dsimp [polarDim]
  exact Int.sub_nonneg.mpr hd

theorem orthDiagDot_eq_diff_sq (a b : Int) :
    orthDiagDot a b = a * a - b * b := by
  dsimp [orthDiagDot]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.neg_add]
  have ha : a * a + b * a + (-(a * b) + -(b * b)) =
      a * a + -(b * b) + (b * a + -(a * b)) := by ac_rfl
  rw [ha, Int.mul_comm b a, Int.add_right_neg, Int.add_zero]

theorem orthDiagDot_unit_zero (a : Int) :
    orthDiagDot a a = 0 := by
  dsimp [orthDiagDot]
  rw [Int.sub_self, Int.mul_zero]

theorem orthDiagDot_neg_swap (a b : Int) :
    orthDiagDot b a = -orthDiagDot a b := by
  rw [orthDiagDot_eq_diff_sq, orthDiagDot_eq_diff_sq, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem incidenceDoubleCount_comm (a b : Int) :
    incidenceDoubleCount a b = incidenceDoubleCount b a := by
  dsimp [incidenceDoubleCount]
  exact Int.mul_comm a b

theorem incidenceDoubleCount_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= incidenceDoubleCount a b :=
  Int.mul_nonneg ha hb

theorem incidenceDoubleCount_scale (k a b : Int) :
    incidenceDoubleCount (k * a) b = k * incidenceDoubleCount a b := by
  dsimp [incidenceDoubleCount]
  exact Int.mul_assoc k a b

theorem secantPairs_zero : secantPairs 0 = 0 := rfl

theorem secantPairs_one : secantPairs 1 = 0 := rfl

theorem secantPairs_nonneg (m : Int) (hm : 1 <= m) :
    0 <= secantPairs m := by
  dsimp [secantPairs]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hm) (Int.sub_nonneg.mpr hm)

theorem secantPairs_step (m : Int) :
    secantPairs (m + 1) - secantPairs m = 2 * m := by
  dsimp [secantPairs]
  have hm : m + 1 - 1 = m := by
    rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  rw [hm]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg, Int.one_mul, Int.mul_one, Int.neg_add, Int.neg_neg]
  have ha : m * m + m + (-(m * m) + m) = (m * m + -(m * m)) + (m + m) := by ac_rfl
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [ha, Int.add_right_neg, Int.zero_add, c2, Int.add_mul, Int.one_mul]

theorem bisecantCovGap_double_step (n s : Int) :
    bisecantCovGap (n + 2) (s + 1) = bisecantCovGap n s := by
  dsimp [bisecantCovGap]
  rw [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : n + 2 + (-(2 * s) + -2) = n + -(2 * s) + (2 + -2) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

end SecantSpreadsD4
