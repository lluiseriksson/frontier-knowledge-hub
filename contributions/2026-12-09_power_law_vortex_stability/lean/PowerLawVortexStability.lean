-- PowerLawVortexStability.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10078

namespace PowerLawVortexStability

def paramA (a1 a2 : Int) : Int := a1 * (2 * a2 - a1)

def paramBCleared (q g2 : Int) : Int := 2 * q - g2

def paramCCleared (aq g2 : Int) : Int := aq - g2

def angularBarrier (m a : Int) : Int := m * m * a

theorem paramA_symmetric (a1 a2 : Int) :
    paramA a1 a2 = paramA (2 * a2 - a1) a2 := by
  dsimp [paramA]
  have h : 2 * a2 - (2 * a2 - a1) = a1 := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : 2 * a2 + (-(2 * a2) + a1) = (2 * a2 + -(2 * a2)) + a1 := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  rw [h, Int.mul_comm]

theorem paramA_peak_gap (a1 a2 : Int) :
    a2 * a2 - paramA a1 a2 = (a1 - a2) * (a1 - a2) := by
  dsimp [paramA]
  have h1 : a1 * (2 * a2 - a1) = a1 * (2 * a2) - a1 * a1 := Int.mul_sub a1 (2 * a2) a1
  have h2 : a1 * (2 * a2) = a1 * a2 + a1 * a2 := by
    have ht : (2 : Int) * a2 = a2 + a2 := by
      have h21 : (2 : Int) = 1 + 1 := rfl
      rw [h21, Int.add_mul, Int.one_mul]
    rw [ht, Int.mul_add]
  have h3 : (a1 - a2) * (a1 - a2) = a1 * a1 - (a1 * a2 + a1 * a2) + a2 * a2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm a2 a1]
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [h1, h2, h3]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem paramA_le_square (a1 a2 : Int) :
    paramA a1 a2 <= a2 * a2 := by
  have hgap : a2 * a2 - paramA a1 a2 = (a1 - a2) * (a1 - a2) := paramA_peak_gap a1 a2
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then
      exact Int.mul_nonneg ht ht
    else
      have hlt : t < 0 := Int.lt_of_not_ge ht
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr hlt)
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      have heq : (-t) * (-t) = t * t := Int.neg_mul_neg t t
      rw [← heq]
      exact Int.mul_nonneg hneg hneg
  have hnn : 0 <= a2 * a2 - paramA a1 a2 := by
    rw [hgap]
    exact hsq (a1 - a2)
  exact Int.sub_nonneg.mp hnn

theorem paramA_pos_of_range (a1 a2 : Int) (h1 : 0 < a1) (h2 : a1 < 2 * a2) :
    0 < paramA a1 a2 := by
  dsimp [paramA]
  exact Int.mul_pos h1 (Int.sub_pos.mpr h2)

theorem paramA_zero_left (a2 : Int) : paramA 0 a2 = 0 := by
  dsimp [paramA]
  simp

theorem paramA_zero_right (a2 : Int) : paramA (2 * a2) a2 = 0 := by
  dsimp [paramA]
  rw [Int.sub_self, Int.mul_zero]

theorem cleared_coupling_relation (p q g2 : Int) :
    p * (paramCCleared (p * q) g2) =
      p * (p * q) - p * g2 := by
  dsimp [paramCCleared]
  exact Int.mul_sub p (p * q) g2

theorem cleared_bc_shift_identity (p q g2 : Int) :
    (paramCCleared (p * q) g2 - p * q) = (paramBCleared q g2 - 2 * q) := by
  dsimp [paramCCleared, paramBCleared]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have hl : p * q + -g2 + -(p * q) = (p * q + -(p * q)) + -g2 := by ac_rfl
  have hr : 2 * q + -g2 + -(2 * q) = (2 * q + -(2 * q)) + -g2 := by ac_rfl
  rw [hl, hr, Int.add_right_neg, Int.add_right_neg, Int.zero_add]

theorem unweighted_b_upper (q : Int) :
    paramBCleared q 2 < 2 * q := by
  dsimp [paramBCleared]
  have hpos : 0 < 2 * q - (2 * q - 2) := by
    have heq : 2 * q - (2 * q - 2) = 2 := by
      rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      have ha : 2 * q + (-(2 * q) + 2) = (2 * q + -(2 * q)) + 2 := by ac_rfl
      rw [ha, Int.add_right_neg, Int.zero_add]
    rw [heq]
    decide
  exact Int.sub_pos.mp hpos

theorem unweighted_b_nonneg (q : Int) (hq : 1 <= q) :
    0 <= paramBCleared q 2 := by
  dsimp [paramBCleared]
  have h2 : 2 <= 2 * q := by
    have hm := Int.mul_le_mul_of_nonneg_left hq (by decide : (0 : Int) <= 2)
    simpa [Int.mul_one] using hm
  exact Int.sub_nonneg.mpr h2

theorem unweighted_b_pos_of_gt1 (q : Int) (hq : 1 < q) :
    0 < paramBCleared q 2 := by
  dsimp [paramBCleared]
  have h2 : 2 < 2 * q := by
    have hq2 : 2 <= q := hq
    have hm := Int.mul_le_mul_of_nonneg_left hq2 (by decide : (0 : Int) <= 2)
    have h4 : (2 : Int) < 2 * 2 := by decide
    exact Int.lt_of_lt_of_le h4 hm
  exact Int.sub_pos.mpr h2

theorem self_similar_profile_balance (beta a1 a2 : Int) :
    beta * (2 * a2 - a1) * a1 + (-a1) * (beta * (2 * a2 - a1)) = 0 := by
  rw [Int.mul_comm (-a1) (beta * (2 * a2 - a1)), Int.mul_neg]
  exact Int.add_right_neg _

theorem similarity_time_exponent_balance (tInvAlpha : Int) :
    (tInvAlpha - 1) + (-tInvAlpha) = -1 := by
  rw [Int.sub_eq_add_neg]
  have ha : tInvAlpha + -1 + -tInvAlpha = (tInvAlpha + -tInvAlpha) + -1 := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem base_vorticity_vanishes_at_critical (beta : Int) :
    beta * (2 - 2) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem angular_barrier_mode2 (a : Int) :
    angularBarrier 2 a = 4 * a := rfl

theorem angular_barrier_gap (m a : Int) :
    angularBarrier m a - angularBarrier 2 a = (m * m - 4) * a := by
  dsimp [angularBarrier]
  rw [← Int.sub_mul]

theorem angular_barrier_strict_m3 (m a : Int) (hm : 3 <= m) (ha : 0 < a) :
    angularBarrier 2 a < angularBarrier m a := by
  have hm0 : 0 <= m - 3 := Int.sub_nonneg.mpr hm
  have hp0 : 0 <= m + 3 := Int.le_trans (by decide : (0 : Int) <= 6) (Int.add_le_add_right hm 3)
  have hnn : 0 <= (m - 3) * (m + 3) := Int.mul_nonneg hm0 hp0
  have hdiff : (m - 3) * (m + 3) = m * m - 9 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add]
    have hc : m * 3 = 3 * m := Int.mul_comm m 3
    have h9 : (3 : Int) * 3 = 9 := rfl
    rw [hc, h9, Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
    have ha : (m * m + 3 * m) + (-(3 * m) + -9) = m * m + (3 * m + -(3 * m)) + -9 := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hdiff] at hnn
  have hm9 : 9 <= m * m := Int.sub_nonneg.mp hnn
  have h5 : 0 < m * m - 4 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (4 : Int) < 9) hm9)
  have hpos : 0 < (m * m - 4) * a := Int.mul_pos h5 ha
  have hgap := angular_barrier_gap m a
  rw [← hgap] at hpos
  exact Int.sub_pos.mp hpos

theorem angular_barrier_monotone (m1 m2 a : Int) (hm : 0 <= m1) (hle : m1 <= m2) (ha : 0 <= a) :
    angularBarrier m1 a <= angularBarrier m2 a := by
  dsimp [angularBarrier]
  have hm2 : 0 <= m2 := Int.le_trans hm hle
  have hd : 0 <= m2 - m1 := Int.sub_nonneg.mpr hle
  have hs : 0 <= m2 + m1 := Int.add_nonneg hm2 hm
  have hnn : 0 <= (m2 - m1) * (m2 + m1) := Int.mul_nonneg hd hs
  have hdiff : (m2 - m1) * (m2 + m1) = m2 * m2 - m1 * m1 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm m1 m2]
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
    have ha : (m2 * m2 + m2 * m1) + (-(m2 * m1) + -(m1 * m1)) =
        m2 * m2 + (m2 * m1 + -(m2 * m1)) + -(m1 * m1) := by ac_rfl
    rw [ha, Int.add_right_neg, Int.add_zero]
  rw [hdiff] at hnn
  exact Int.mul_le_mul_of_nonneg_right (Int.sub_nonneg.mp hnn) ha

theorem weighted_gamma_monotone_b (q g1 g2 : Int) (hg : g1 <= g2) :
    paramBCleared q g2 <= paramBCleared q g1 := by
  dsimp [paramBCleared]
  have hneg : -g2 <= -g1 := Int.neg_le_neg hg
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg (2 * q)

theorem weighted_gamma_monotone_c (aq g1 g2 : Int) (hg : g1 <= g2) :
    paramCCleared aq g2 <= paramCCleared aq g1 := by
  dsimp [paramCCleared]
  have hneg : -g2 <= -g1 := Int.neg_le_neg hg
  simp only [Int.sub_eq_add_neg]
  exact Int.add_le_add_left hneg aq

end PowerLawVortexStability
