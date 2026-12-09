namespace MonotoneOperatorFineGradGap

def saddleMono (muF dtSq muG dpSq kCross : Int) : Int :=
  muF * dtSq + kCross + (muG * dpSq - kCross)
def mintyLower (normDz normDt : Int) : Int := normDz * normDz - normDt * normDz
def resolventErr (nu gap : Int) : Int := nu * gap
def stronglyMonoMargin (nu uSq : Int) : Int := nu * uSq
def regResidual (uSq kTerm : Int) : Int := uSq - kTerm

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_saddle_skew_cancel (muF dtSq muG dpSq kCross : Int) :
    saddleMono muF dtSq muG dpSq kCross = muF * dtSq + muG * dpSq := by
  dsimp [saddleMono]
  have s1 : muG * dpSq - kCross = muG * dpSq + -kCross := Int.sub_eq_add_neg
  rw [s1, swap4 (muF * dtSq) kCross (muG * dpSq) (-kCross), Int.add_right_neg, Int.add_zero]

theorem thm02_saddle_skew_zero_limit (kCross : Int) :
    saddleMono 0 0 0 0 kCross = 0 := by
  rw [thm01_saddle_skew_cancel 0 0 0 0 kCross]
  decide

theorem thm03_saddle_monotone_nonneg (muF dtSq muG dpSq kCross : Int)
    (hf : 0 ≤ muF) (hdt : 0 ≤ dtSq) (hg : 0 ≤ muG) (hdp : 0 ≤ dpSq) :
    0 ≤ saddleMono muF dtSq muG dpSq kCross := by
  rw [thm01_saddle_skew_cancel muF dtSq muG dpSq kCross]
  exact Int.add_nonneg (Int.mul_nonneg hf hdt) (Int.mul_nonneg hg hdp)

theorem thm04_minty_nonexpansive_nonneg (normDz normDt : Int)
    (hz : 0 ≤ normDz) (hne : normDt ≤ normDz) :
    0 ≤ mintyLower normDz normDt := by
  dsimp [mintyLower]
  rw [← Int.sub_mul]
  exact Int.mul_nonneg (Int.sub_nonneg.mpr hne) hz

theorem thm05_minty_contractive_strict_pos (normDz normDt : Int)
    (hz : 0 < normDz) (hcon : normDt < normDz) :
    0 < mintyLower normDz normDt := by
  dsimp [mintyLower]
  rw [← Int.sub_mul]
  exact Int.mul_pos (Int.sub_pos.mpr hcon) hz

theorem thm06_minty_identity_at_equality (normDz : Int) :
    mintyLower normDz normDz = 0 := by
  dsimp [mintyLower]
  exact Int.sub_self (normDz * normDz)

theorem thm07_strongly_mono_nonneg (nu u : Int) (hnu : 0 ≤ nu) :
    0 ≤ stronglyMonoMargin nu (u * u) :=
  Int.mul_nonneg hnu (sq_nonneg u)

theorem thm08_strongly_mono_pos (nu u : Int) (hnu : 0 < nu) (hu : u ≠ 0) :
    0 < stronglyMonoMargin nu (u * u) := by
  dsimp [stronglyMonoMargin]
  have hsq : 0 < u * u := by
    cases Int.lt_trichotomy u 0 with
    | inl hn =>
      have hp : 0 < -u := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp hp
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hu hz)
      | inr hp => exact Int.mul_pos hp hp
  exact Int.mul_pos hnu hsq

theorem thm09_strongly_mono_monotone_nu (uSq nu1 nu2 : Int) (hu : 0 ≤ uSq) (hnu : nu1 ≤ nu2) :
    stronglyMonoMargin nu1 uSq ≤ stronglyMonoMargin nu2 uSq :=
  Int.mul_le_mul_of_nonneg_right hnu hu

theorem thm10_monotone_symmetry_sign (au av u v : Int) :
    (av - au) * (v - u) = (au - av) * (u - v) := by
  have f1 : av - au = -(au - av) := by
    have s1 : av - au = av + -au := Int.sub_eq_add_neg
    have s2 : au - av = au + -av := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm av (-au)]
  have f2 : v - u = -(u - v) := by
    have s1 : v - u = v + -u := Int.sub_eq_add_neg
    have s2 : u - v = u + -v := Int.sub_eq_add_neg
    rw [s1, s2, Int.neg_add, Int.neg_neg, Int.add_comm v (-u)]
  rw [f1, f2, Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm11_reg_residual_nonneg (uSq kTerm : Int) (h : kTerm ≤ uSq) :
    0 ≤ regResidual uSq kTerm := by
  dsimp [regResidual]
  exact Int.sub_nonneg.mpr h

theorem thm12_reg_residual_antitone (uSq k1 k2 : Int) (hk : k1 ≤ k2) :
    regResidual uSq k2 ≤ regResidual uSq k1 := by
  dsimp [regResidual]
  exact Int.sub_le_sub_left hk uSq

theorem thm13_saddle_skew_even_in_k (muF dtSq muG dpSq kCross : Int) :
    saddleMono muF dtSq muG dpSq (-kCross) = saddleMono muF dtSq muG dpSq kCross := by
  rw [thm01_saddle_skew_cancel, thm01_saddle_skew_cancel]

theorem thm14_resolvent_gap_monotone (nu g1 g2 : Int) (hnu : 0 ≤ nu) (hg : g1 ≤ g2) :
    resolventErr nu g1 ≤ resolventErr nu g2 :=
  Int.mul_le_mul_of_nonneg_left hg hnu

theorem thm15_minty_antitone_in_normDt (normDz dt1 dt2 : Int) (hz : 0 ≤ normDz) (hdt : dt1 ≤ dt2) :
    mintyLower normDz dt2 ≤ mintyLower normDz dt1 := by
  dsimp [mintyLower]
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hdt hz) (normDz * normDz)

theorem thm16_bilinear_skew_dot (t1 t2 p1 p2 k : Int) :
    t1 * (k * p1) + p2 * (-(k * t2)) + (t2 * (k * p2) + p1 * (-(k * t1))) =
      k * (t1 * p1 - t1 * p1 + (t2 * p2 - t2 * p2)) := by
  have f1 : t1 * (k * p1) = k * (t1 * p1) := by
    rw [← Int.mul_assoc t1 k p1, Int.mul_comm t1 k, Int.mul_assoc k t1 p1]
  have f2 : p2 * (-(k * t2)) = -(k * (t2 * p2)) := by
    rw [Int.mul_neg, ← Int.mul_assoc p2 k t2, Int.mul_comm p2 k, Int.mul_assoc k p2 t2, Int.mul_comm p2 t2]
  have f3 : t2 * (k * p2) = k * (t2 * p2) := by
    rw [← Int.mul_assoc t2 k p2, Int.mul_comm t2 k, Int.mul_assoc k t2 p2]
  have f4 : p1 * (-(k * t1)) = -(k * (t1 * p1)) := by
    rw [Int.mul_neg, ← Int.mul_assoc p1 k t1, Int.mul_comm p1 k, Int.mul_assoc k p1 t1, Int.mul_comm p1 t1]
  rw [f1, f2, f3, f4, Int.sub_self (t1 * p1), Int.sub_self (t2 * p2), Int.add_zero, Int.mul_zero]
  rw [Int.add_comm (k * (t2 * p2)) (-(k * (t1 * p1))),
      swap4 (k * (t1 * p1)) (-(k * (t2 * p2))) (-(k * (t1 * p1))) (k * (t2 * p2)),
      Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem thm17_zero_gap_at_solution (nu : Int) : resolventErr nu 0 = 0 :=
  Int.mul_zero nu

theorem thm18_minty_lower_factor (normDz normDt : Int) :
    mintyLower normDz normDt = (normDz - normDt) * normDz := by
  dsimp [mintyLower]
  rw [Int.sub_mul]

theorem thm19_strongly_mono_zero_at_root (nu : Int) :
    stronglyMonoMargin nu 0 = 0 := Int.mul_zero nu

theorem thm20_saddle_monotone_add_bound (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a ≤ a + b ∧ b ≤ a + b := by
  have h1 := Int.add_le_add_left hb a
  have h2 := Int.add_le_add_right ha b
  rw [Int.add_zero] at h1
  rw [Int.zero_add] at h2
  exact And.intro h1 h2

end MonotoneOperatorFineGradGap
