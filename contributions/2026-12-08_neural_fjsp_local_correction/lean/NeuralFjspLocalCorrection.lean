namespace NeuralFjspLocalCorrection

/-- Scaled logistic derivative on `[0, D]`: `gScaled q D = q * (D - q)`. -/
def gScaled (q D : Int) : Int := q * (D - q)

/-- Scaled numerator of `H_rat(q) = (2 q - D) / (q (D - q))`. -/
def hRatNum (q D : Int) : Int := 2 * q - D

/-- PIPS drift `eta * (rho - p)`. -/
def pipsDrift (eta rho p : Int) : Int := eta * (rho - p)

/-- Constructive decrease scaled numerator `d2 * (D - xi)`. -/
def kappaNum (d2 D xi : Int) : Int := d2 * (D - xi)

theorem logistic_max_identity (q D : Int) : D * D - 4 * gScaled q D = (2 * q - D) * (2 * q - D) := by
  dsimp [gScaled]
  have hr : (2 * q - D) * (2 * q - D) = 4 * (q * q) - 4 * (q * D) + D * D := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hqq : 2 * q * (2 * q) = 4 * (q * q) := by
      rw [Int.mul_assoc 2 q (2 * q)]
      have hm : q * (2 * q) = 2 * (q * q) := by
        rw [← Int.mul_assoc q 2 q, Int.mul_comm q 2, Int.mul_assoc 2 q q]
      rw [hm, ← Int.mul_assoc 2 2 (q * q)]
      rfl
    have hqd1 : 2 * q * D = 2 * (q * D) := Int.mul_assoc 2 q D
    have hqd2 : D * (2 * q) = 2 * (q * D) := by
      rw [Int.mul_comm D (2 * q), Int.mul_assoc 2 q D]
    rw [hqq, hqd1, hqd2]
    have hsub : 4 * (q * q) - 2 * (q * D) - (2 * (q * D) - D * D) =
        4 * (q * q) - 4 * (q * D) + D * D := by
      rw [Int.sub_eq_add_neg (a := 4 * (q * q) - 2 * (q * D)) (b := 2 * (q * D) - D * D)]
      rw [Int.sub_eq_add_neg (a := 2 * (q * D)) (b := D * D)]
      rw [Int.neg_add (a := 2 * (q * D)) (b := -(D * D))]
      rw [Int.neg_neg]
      rw [Int.sub_eq_add_neg (a := 4 * (q * q)) (b := 2 * (q * D))]
      rw [← Int.add_assoc (4 * (q * q) + -(2 * (q * D))) (-(2 * (q * D))) (D * D)]
      rw [Int.add_assoc (4 * (q * q)) (-(2 * (q * D))) (-(2 * (q * D)))]
      have h22 : -(2 * (q * D)) + -(2 * (q * D)) = -(4 * (q * D)) := by
        rw [← Int.neg_add (a := 2 * (q * D)) (b := 2 * (q * D))]
        have hs : 2 * (q * D) + 2 * (q * D) = (2 + 2) * (q * D) :=
          (Int.add_mul 2 2 (q * D)).symm
        rw [hs]
        rfl
      rw [h22, ← Int.sub_eq_add_neg (a := 4 * (q * q)) (b := 4 * (q * D))]
    exact hsub
  rw [hr]
  have hl : D * D - 4 * (q * (D - q)) = 4 * (q * q) - 4 * (q * D) + D * D := by
    have hmul : q * (D - q) = q * D - q * q := Int.mul_sub q D q
    rw [hmul, Int.mul_sub 4 (q * D) (q * q)]
    rw [Int.sub_eq_add_neg (a := D * D) (b := 4 * (q * D) - 4 * (q * q))]
    rw [Int.sub_eq_add_neg (a := 4 * (q * D)) (b := 4 * (q * q))]
    rw [Int.neg_add (a := 4 * (q * D)) (b := -(4 * (q * q))), Int.neg_neg]
    rw [Int.sub_eq_add_neg (a := 4 * (q * q)) (b := 4 * (q * D))]
    rw [Int.add_comm (D * D) (-(4 * (q * D)) + 4 * (q * q))]
    rw [Int.add_comm (-(4 * (q * D))) (4 * (q * q))]
  exact hl

theorem logistic_max_le (q D : Int) : 4 * gScaled q D <= D * D := by
  have hsq : 0 <= (2 * q - D) * (2 * q - D) := by
    cases Int.le_total 0 (2 * q - D) with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= 0 - (2 * q - D) := Int.sub_nonneg.mpr hn
      rw [Int.zero_sub] at h0
      have hmul : 0 <= (-(2 * q - D)) * (-(2 * q - D)) := Int.mul_nonneg h0 h0
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hmul
      exact hmul
  rw [← logistic_max_identity q D] at hsq
  exact Int.sub_nonneg.mp hsq

theorem logistic_symmetry (q D : Int) : gScaled (D - q) D = gScaled q D := by
  dsimp [gScaled]
  have h : D - (D - q) = q := by
    rw [Int.sub_eq_add_neg (a := D) (b := D - q)]
    rw [Int.sub_eq_add_neg (a := D) (b := q)]
    rw [Int.neg_add (a := D) (b := -q), Int.neg_neg]
    rw [← Int.add_assoc D (-D) q, Int.add_right_neg, Int.zero_add]
  rw [h, Int.mul_comm (D - q) q]

theorem logistic_pos_interior {q D : Int} (hq : 0 < q) (hD : q < D) : 0 < gScaled q D := by
  dsimp [gScaled]
  exact Int.mul_pos hq (Int.sub_pos.mpr hD)

theorem threshold_double_separation (_d1 d2 : Int) : 2 * d2 = d2 + d2 := by
  have h : (1 + 1) * d2 = 1 * d2 + 1 * d2 := Int.add_mul 1 1 d2
  rw [Int.one_mul] at h
  exact h

theorem threshold_gap_positive {d2 : Int} (hd2 : 0 < d2) : d2 < 2 * d2 := by
  rw [threshold_double_separation d2 d2]
  have h : d2 + 0 < d2 + d2 := Int.add_lt_add_left hd2 d2
  rw [Int.add_zero] at h
  exact h

theorem threshold_strict_order {d1 d2 : Int} (_hd1 : 0 < d1) (hd2 : 0 < d2) (hlt : d2 < d1) :
    0 < d2 /\ d2 < 2 * d2 /\ d2 < d1 /\ 2 * d2 < 2 * d1 := by
  refine ⟨hd2, threshold_gap_positive hd2, hlt, ?_⟩
  exact Int.mul_lt_mul_of_pos_left hlt (by decide : (0 : Int) < 2)

theorem hRatNum_antisymm (q D : Int) : hRatNum (D - q) D = -hRatNum q D := by
  dsimp [hRatNum]
  rw [Int.mul_sub 2 D q]
  rw [Int.sub_eq_add_neg (a := 2 * D - 2 * q) (b := D)]
  rw [Int.sub_eq_add_neg (a := 2 * D) (b := 2 * q)]
  rw [Int.add_assoc (2 * D) (-(2 * q)) (-D)]
  rw [Int.add_comm (-(2 * q)) (-D)]
  rw [← Int.add_assoc (2 * D) (-D) (-(2 * q))]
  have h2d : 2 * D + -D = D := by
    have hs : 2 * D + -1 * D = (2 + -1) * D := (Int.add_mul 2 (-1) D).symm
    have hm1 : -1 * D = -D := by rw [Int.neg_mul 1 D, Int.one_mul]
    rw [hm1] at hs
    rw [hs]
    exact Int.one_mul D
  rw [h2d]
  rw [Int.sub_eq_add_neg (a := 2 * q) (b := D)]
  rw [Int.neg_add (a := 2 * q) (b := -D), Int.neg_neg, Int.add_comm D (-(2 * q))]

theorem hRat_midpoint_zero (q : Int) : hRatNum q (2 * q) = 0 := by
  dsimp [hRatNum]
  exact Int.sub_self (2 * q)

theorem hRatNum_strict_mono {q1 q2 D : Int} (h : q1 < q2) : hRatNum q1 D < hRatNum q2 D := by
  dsimp [hRatNum]
  have hm : 2 * q1 < 2 * q2 := Int.mul_lt_mul_of_pos_left h (by decide : (0 : Int) < 2)
  exact Int.sub_lt_sub_right hm D

theorem odds_cross_product_identity (q1 q2 D : Int) :
    q2 * (D - q1) - q1 * (D - q2) = (q2 - q1) * D := by
  rw [Int.mul_sub q2 D q1, Int.mul_sub q1 D q2]
  rw [Int.sub_eq_add_neg (a := q2 * D - q2 * q1) (b := q1 * D - q1 * q2)]
  rw [Int.sub_eq_add_neg (a := q1 * D) (b := q1 * q2), Int.neg_add (a := q1 * D) (b := -(q1 * q2)), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := q2 * D) (b := q2 * q1)]
  rw [Int.mul_comm q2 q1]
  rw [← Int.add_assoc (q2 * D + -(q1 * q2)) (-(q1 * D)) (q1 * q2)]
  rw [Int.add_assoc (q2 * D) (-(q1 * q2)) (-(q1 * D))]
  rw [Int.add_comm (-(q1 * q2)) (-(q1 * D))]
  rw [← Int.add_assoc (q2 * D) (-(q1 * D)) (-(q1 * q2))]
  rw [Int.add_assoc (q2 * D + -(q1 * D)) (-(q1 * q2)) (q1 * q2)]
  rw [Int.add_left_neg, Int.add_zero]
  rw [← Int.sub_eq_add_neg (a := q2 * D) (b := q1 * D)]
  exact (Int.sub_mul q2 q1 D).symm

theorem odds_strict_mono {q1 q2 D : Int} (hD : 0 < D) (hq : q1 < q2) :
    q1 * (D - q2) < q2 * (D - q1) := by
  have hpos : 0 < (q2 - q1) * D := Int.mul_pos (Int.sub_pos.mpr hq) hD
  rw [← odds_cross_product_identity q1 q2 D] at hpos
  exact Int.sub_pos.mp hpos

theorem hRat_diff_cross_pos {q1 q2 D : Int} (hD : 0 < D) (hq1 : 0 < q1) (hq12 : q1 < q2)
    (hq2 : q2 < D) :
    0 < (q2 - q1) * (q1 * q2 + (D - q1) * (D - q2)) := by
  have hp1 : 0 < q1 * q2 := Int.mul_pos hq1 (Int.lt_trans hq1 hq12)
  have hp2 : 0 < (D - q1) * (D - q2) :=
    Int.mul_pos (Int.sub_pos.mpr (Int.lt_trans hq12 hq2)) (Int.sub_pos.mpr hq2)
  have _ := hD
  exact Int.mul_pos (Int.sub_pos.mpr hq12) (Int.add_pos hp1 hp2)

theorem pips_drift_pos_iff {eta rho p : Int} (heta : 0 < eta) (hlt : p < rho) :
    0 < pipsDrift eta rho p := by
  dsimp [pipsDrift]
  exact Int.mul_pos heta (Int.sub_pos.mpr hlt)

theorem pips_drift_neg_iff {eta rho p : Int} (heta : 0 < eta) (hgt : rho < p) :
    pipsDrift eta rho p < 0 := by
  dsimp [pipsDrift]
  have hn : rho - p < 0 := by
    have h0 : rho + -p < p + -p := Int.add_lt_add_right hgt (-p)
    rw [Int.add_right_neg, ← Int.sub_eq_add_neg (a := rho) (b := p)] at h0
    exact h0
  exact Int.mul_neg_of_pos_of_neg heta hn

theorem pips_drift_zero_iff (eta p : Int) : pipsDrift eta p p = 0 := by
  dsimp [pipsDrift]
  rw [Int.sub_self, Int.mul_zero]

theorem pips_drift_sum_two (eta r1 r2 p1 p2 : Int) :
    pipsDrift eta r1 p1 + pipsDrift eta r2 p2 = eta * ((r1 + r2) - (p1 + p2)) := by
  dsimp [pipsDrift]
  rw [← Int.mul_add eta (r1 - p1) (r2 - p2)]
  have h : (r1 - p1) + (r2 - p2) = (r1 + r2) - (p1 + p2) := by
    rw [Int.sub_eq_add_neg (a := r1) (b := p1), Int.sub_eq_add_neg (a := r2) (b := p2)]
    rw [Int.sub_eq_add_neg (a := r1 + r2) (b := p1 + p2), Int.neg_add (a := p1) (b := p2)]
    rw [← Int.add_assoc (r1 + -p1) r2 (-p2), Int.add_assoc r1 (-p1) r2]
    rw [Int.add_comm (-p1) r2, ← Int.add_assoc r1 r2 (-p1), Int.add_assoc (r1 + r2) (-p1) (-p2)]
  rw [h]

theorem pips_drift_balanced_zero {eta r1 r2 p1 p2 D : Int} (hr : r1 + r2 = D) (hp : p1 + p2 = D) :
    pipsDrift eta r1 p1 + pipsDrift eta r2 p2 = 0 := by
  rw [pips_drift_sum_two, hr, hp, Int.sub_self, Int.mul_zero]

theorem kappa_pos {d2 D xi : Int} (hd2 : 0 < d2) (hxi : xi < D) : 0 < kappaNum d2 D xi := by
  dsimp [kappaNum]
  exact Int.mul_pos hd2 (Int.sub_pos.mpr hxi)

theorem kappa_anti_mono_xi {d2 D xi1 xi2 : Int} (hd2 : 0 < d2) (h : xi1 <= xi2) :
    kappaNum d2 D xi2 <= kappaNum d2 D xi1 := by
  dsimp [kappaNum]
  have hs : D - xi2 <= D - xi1 := Int.sub_le_sub_left h D
  exact Int.mul_le_mul_of_nonneg_left hs (Int.le_of_lt hd2)

end NeuralFjspLocalCorrection
