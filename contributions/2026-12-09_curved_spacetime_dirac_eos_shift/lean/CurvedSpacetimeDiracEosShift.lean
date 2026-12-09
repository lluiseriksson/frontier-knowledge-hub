namespace CurvedSpacetimeDiracEosShift

def confGapNum (xiNum xiDen : Int) : Int := 6 * xiNum - xiDen
def p1ShiftScaled (xiNum xiDen r d1 : Int) : Int := confGapNum xiNum xiDen * r * d1
def p2ShiftScaled (xiNum xiDen r d2 : Int) : Int :=
  confGapNum xiNum xiDen * confGapNum xiNum xiDen * (r * r) * d2
def pgLapseSq (eNu phi : Int) : Int := eNu + phi * phi
def schwRadiusFactorNum (r twoGm : Int) : Int := r - twoGm
def eulerTrace (eps p ts mun : Int) : Int := eps + p - (ts + mun)

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_conformal_gap_zero_at_one_sixth (k : Int) :
    confGapNum k (6 * k) = 0 := by
  dsimp [confGapNum]
  rw [Int.sub_self]

theorem thm02_conformal_p1_vanishes (k r d1 : Int) :
    p1ShiftScaled k (6 * k) r d1 = 0 := by
  dsimp [p1ShiftScaled]
  rw [thm01_conformal_gap_zero_at_one_sixth k, Int.zero_mul, Int.zero_mul]

theorem thm03_conformal_p2_vanishes (k r d2 : Int) :
    p2ShiftScaled k (6 * k) r d2 = 0 := by
  dsimp [p2ShiftScaled]
  rw [thm01_conformal_gap_zero_at_one_sixth k, Int.zero_mul, Int.zero_mul, Int.zero_mul]

theorem thm04_p2_curvature_nonneg (xiNum xiDen r d2 : Int) (hd : 0 ≤ d2) :
    0 ≤ p2ShiftScaled xiNum xiDen r d2 := by
  dsimp [p2ShiftScaled]
  exact Int.mul_nonneg (Int.mul_nonneg (sq_nonneg (confGapNum xiNum xiDen)) (sq_nonneg r)) hd

theorem thm05_p2_even_in_curvature (xiNum xiDen r d2 : Int) :
    p2ShiftScaled xiNum xiDen (-r) d2 = p2ShiftScaled xiNum xiDen r d2 := by
  dsimp [p2ShiftScaled]
  have hr : (-r) * (-r) = r * r := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hr]

theorem thm06_minimal_coupling_p1_neg (r d1 : Int) (hr : 0 < r) (hd : 0 < d1) :
    p1ShiftScaled 0 1 r d1 < 0 := by
  dsimp [p1ShiftScaled, confGapNum]
  have hp := Int.mul_pos hr hd
  have hm1 : (-1 : Int) * r = -r := by rw [Int.neg_mul, Int.one_mul]
  rw [hm1, Int.neg_mul]
  have hn := Int.neg_lt_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem thm07_pg_lapse_ge_metric (eNu phi : Int) :
    eNu ≤ pgLapseSq eNu phi := by
  dsimp [pgLapseSq]
  have ha := Int.add_le_add_left (sq_nonneg phi) eNu
  rw [Int.add_zero] at ha
  exact ha

theorem thm08_pg_lapse_strict_ge_when_shift (eNu phi : Int) (hp : phi ≠ 0) :
    eNu < pgLapseSq eNu phi := by
  dsimp [pgLapseSq]
  have hsq : 0 < phi * phi := by
    cases Int.lt_trichotomy phi 0 with
    | inl hn =>
      have hp0 : 0 < -phi := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp0 hp0
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hp hz)
      | inr hp0 => exact Int.mul_pos hp0 hp0
  have ha := Int.add_lt_add_left hsq eNu
  rw [Int.add_zero] at ha
  exact ha

theorem thm09_pg_lorentz_boost_identity (eNu phi : Int) :
    pgLapseSq eNu phi - phi * phi = eNu := by
  dsimp [pgLapseSq]
  have s1 : eNu + phi * phi - phi * phi = eNu + phi * phi + -(phi * phi) := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem thm10_pg_static_lapse_matches_schw (eNu : Int) :
    pgLapseSq eNu 0 = eNu := by
  dsimp [pgLapseSq]
  exact Int.add_zero eNu

theorem thm11_pg_shift_even (eNu phi : Int) :
    pgLapseSq eNu (-phi) = pgLapseSq eNu phi := by
  dsimp [pgLapseSq]
  have hp : (-phi) * (-phi) = phi * phi := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hp]

theorem thm12_outside_horizon_pos (r twoGm : Int) (h : twoGm < r) :
    0 < schwRadiusFactorNum r twoGm := Int.sub_pos.mpr h

theorem thm13_at_horizon_zero (twoGm : Int) :
    schwRadiusFactorNum twoGm twoGm = 0 := Int.sub_self twoGm

theorem thm14_thermo_euler_conservation (ts mun p : Int) :
    eulerTrace (ts + mun - p) p ts mun = 0 := by
  dsimp [eulerTrace]
  have s1 : ts + mun - p = ts + mun + -p := Int.sub_eq_add_neg
  rw [s1, Int.add_assoc (ts + mun) (-p) p, Int.add_left_neg, Int.add_zero, Int.sub_self]

theorem thm15_conformal_gap_zero_iff (xiNum xiDen : Int) (h : confGapNum xiNum xiDen = 0) :
    6 * xiNum = xiDen := by
  dsimp [confGapNum] at h
  exact Int.sub_eq_zero.mp h

theorem thm16_massless_p1_nonpos (r muSq tSq : Int) (hr : 0 ≤ r) (hm : 0 ≤ muSq) (ht : 0 ≤ tSq) :
    -(r * (muSq + tSq)) ≤ 0 := by
  have hp := Int.mul_nonneg hr (Int.add_nonneg hm ht)
  have hn := Int.neg_le_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem thm17_pg_lapse_monotone_shift (eNu p1 p2 : Int) (hp : p1 * p1 ≤ p2 * p2) :
    pgLapseSq eNu p1 ≤ pgLapseSq eNu p2 := by
  dsimp [pgLapseSq]
  exact Int.add_le_add_left hp eNu

theorem thm18_p2_monotone_in_r_sq (xiNum xiDen r1 r2 d2 : Int) (hd : 0 ≤ d2) (hr : r1 * r1 ≤ r2 * r2) :
    p2ShiftScaled xiNum xiDen r1 d2 ≤ p2ShiftScaled xiNum xiDen r2 d2 := by
  dsimp [p2ShiftScaled]
  exact Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left hr (sq_nonneg (confGapNum xiNum xiDen))) hd

theorem thm19_pg_pythagorean_345 : pgLapseSq (3 * 3) 4 = 5 * 5 := by decide

theorem thm20_flat_zero_curvature_p1_p2 (xiNum xiDen d1 d2 : Int) :
    p1ShiftScaled xiNum xiDen 0 d1 = 0 ∧ p2ShiftScaled xiNum xiDen 0 d2 = 0 :=
  And.intro
    (by dsimp [p1ShiftScaled]; rw [Int.mul_zero, Int.zero_mul])
    (by dsimp [p2ShiftScaled]; rw [Int.mul_zero, Int.zero_mul])

end CurvedSpacetimeDiracEosShift
