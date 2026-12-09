-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace CompanderDflSupport

def tildeBin (b eps k : Int) : Int := b + eps * k

theorem compander_strict_step (b1 b2 eps k : Int) (hb : b1 <= b2) (he : 0 < eps) :
    tildeBin b1 eps k < tildeBin b2 eps (k + 1) := by
  unfold tildeBin
  have hk : eps * (k + 1) = eps * k + eps := by
    rw [Int.mul_add, Int.mul_one]
  rw [hk, ← Int.add_assoc b2 (eps * k) eps]
  have hle : b1 + eps * k <= b2 + eps * k := Int.add_le_add_right hb (eps * k)
  have hlt : b2 + eps * k < (b2 + eps * k) + eps := by
    have hz : 0 < ((b2 + eps * k) + eps) - (b2 + eps * k) := by
      rw [Int.add_comm (b2 + eps * k) eps, Int.add_sub_cancel]
      exact he
    exact Int.sub_pos.mp hz
  exact Int.lt_of_le_of_lt hle hlt

theorem running_max_monotone (r1 r2 : Int) :
    r1 <= (if r1 < r2 then r2 else r1) := by
  split
  case isTrue hlt => exact Int.le_of_lt hlt
  case isFalse _ => exact Int.le_refl r1

theorem running_max_ge_second (r1 r2 : Int) :
    r2 <= (if r1 < r2 then r2 else r1) := by
  split
  case isTrue _ => exact Int.le_refl r2
  case isFalse hn => exact Int.not_lt.mp hn

def dflNum2 (p0 p1 c0 c1 : Int) : Int := p0 * c0 + p1 * c1

theorem dfl_nonneg (p0 p1 c0 c1 : Int)
    (hp0 : 0 <= p0) (hp1 : 0 <= p1) (hc0 : 0 <= c0) (hc1 : 0 <= c1) :
    0 <= dflNum2 p0 p1 c0 c1 :=
  Int.add_nonneg (Int.mul_nonneg hp0 hc0) (Int.mul_nonneg hp1 hc1)

theorem dfl_le_upper_support (p0 p1 c0 c1 a s : Int)
    (hp0 : 0 <= p0) (hp1 : 0 <= p1) (hc0 : c0 <= a) (hc1 : c1 <= a) (hsum : p0 + p1 = s) :
    dflNum2 p0 p1 c0 c1 <= s * a := by
  unfold dflNum2
  have h1 : p0 * c0 <= p0 * a := Int.mul_le_mul_of_nonneg_left hc0 hp0
  have h2 : p1 * c1 <= p1 * a := Int.mul_le_mul_of_nonneg_left hc1 hp1
  have hsum_le := Int.add_le_add h1 h2
  rw [← Int.add_mul, hsum] at hsum_le
  exact hsum_le

theorem dfl_ge_lower_support (p0 p1 c0 c1 a s : Int)
    (hp0 : 0 <= p0) (hp1 : 0 <= p1) (hc0 : a <= c0) (hc1 : a <= c1) (hsum : p0 + p1 = s) :
    s * a <= dflNum2 p0 p1 c0 c1 := by
  unfold dflNum2
  have h1 : p0 * a <= p0 * c0 := Int.mul_le_mul_of_nonneg_left hc0 hp0
  have h2 : p1 * a <= p1 * c1 := Int.mul_le_mul_of_nonneg_left hc1 hp1
  have hsum_le := Int.add_le_add h1 h2
  rw [← Int.add_mul, hsum] at hsum_le
  exact hsum_le

theorem stock_dfl_uniform_step (k : Int) :
    (k + 1) - k = 1 := by
  rw [Int.add_comm k 1, Int.add_sub_cancel]

def supportFloor (qscaled floorVal : Int) : Int :=
  if qscaled < floorVal then floorVal else qscaled

theorem support_ge_floor (qscaled floorVal : Int) :
    floorVal <= supportFloor qscaled floorVal :=
  running_max_ge_second qscaled floorVal

theorem support_ge_quantile (qscaled floorVal : Int) :
    qscaled <= supportFloor qscaled floorVal :=
  running_max_monotone qscaled floorVal

theorem support_floor_monotone (q1 q2 floorVal : Int) (hq : q1 <= q2) :
    supportFloor q1 floorVal <= supportFloor q2 floorVal := by
  unfold supportFloor
  split
  case isTrue _ => exact running_max_ge_second q2 floorVal
  case isFalse _ => exact Int.le_trans hq (running_max_monotone q2 floorVal)

def scaledAnchor (a tc t0 : Int) : Int := a * (tc - t0)

theorem scaled_anchor_zero_at_left (a t0 : Int) :
    scaledAnchor a t0 t0 = 0 := by
  unfold scaledAnchor
  rw [Int.sub_self, Int.mul_zero]

theorem scaled_anchor_monotone (a tc1 tc2 t0 : Int) (ha : 0 <= a) (ht : tc1 <= tc2) :
    scaledAnchor a tc1 t0 <= scaledAnchor a tc2 t0 := by
  unfold scaledAnchor
  have s1 : tc1 - t0 = tc1 + -t0 := Int.sub_eq_add_neg
  have s2 : tc2 - t0 = tc2 + -t0 := Int.sub_eq_add_neg
  have hd : tc1 - t0 <= tc2 - t0 := by
    rw [s1, s2]
    exact Int.add_le_add_right ht (-t0)
  exact Int.mul_le_mul_of_nonneg_left hd ha

theorem scaled_anchor_strict (a tc1 tc2 t0 : Int) (ha : 0 < a) (ht : tc1 < tc2) :
    scaledAnchor a tc1 t0 < scaledAnchor a tc2 t0 := by
  unfold scaledAnchor
  have hpos : 0 < a * (tc2 - tc1) := Int.mul_pos ha (Int.sub_pos.mpr ht)
  have hdiff : a * (tc2 - t0) - a * (tc1 - t0) = a * (tc2 - tc1) := by
    rw [← Int.mul_sub]
    have hc : (tc2 - t0) - (tc1 - t0) = tc2 - tc1 := by
      have s1 : tc2 - t0 = tc2 + -t0 := Int.sub_eq_add_neg
      have s2 : tc1 - t0 = tc1 + -t0 := Int.sub_eq_add_neg
      have s3 : (tc2 + -t0) - (tc1 + -t0) = (tc2 + -t0) + -(tc1 + -t0) := Int.sub_eq_add_neg
      have s4 : tc2 - tc1 = tc2 + -tc1 := Int.sub_eq_add_neg
      rw [s1, s2, s3, s4, Int.neg_add, Int.add_assoc tc2 (-t0) (-tc1 + -(-t0)),
        Int.add_left_comm (-t0) (-tc1) (-(-t0)), Int.add_right_neg (-t0), Int.add_zero]
    rw [hc]
  exact Int.sub_pos.mp (by rw [hdiff]; exact hpos)

def kgrgNormDiff (x mu s2 : Int) : Int := x - mu - s2

theorem jacobian_shift_identity (x mu s2 : Int) :
    kgrgNormDiff (x + s2) mu s2 = x - mu := by
  unfold kgrgNormDiff
  have ha : x + s2 - mu = (x - mu) + s2 := by
    have e1 : x + s2 - mu = x + s2 + -mu := Int.sub_eq_add_neg
    have e2 : x - mu = x + -mu := Int.sub_eq_add_neg
    rw [e1, e2, Int.add_assoc, Int.add_comm s2 (-mu), ← Int.add_assoc]
  rw [ha, Int.add_sub_cancel]

def binMidpoint2 (c0 c1 : Int) : Int := c0 + c1

theorem uniform_midpoint_sum (c0 d : Int) :
    binMidpoint2 c0 (c0 + d) = 2 * c0 + d := by
  unfold binMidpoint2
  rw [← Int.add_assoc, ← Int.two_mul c0]

theorem dfl_shift_linearity (p0 p1 c0 c1 delta s : Int) (hsum : p0 + p1 = s) :
    dflNum2 p0 p1 (c0 + delta) (c1 + delta) = dflNum2 p0 p1 c0 c1 + s * delta := by
  unfold dflNum2
  rw [Int.mul_add, Int.mul_add, ← hsum, Int.add_mul p0 p1 delta]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem dfl_linear_in_scale (p0 p1 c0 c1 k : Int) :
    dflNum2 p0 p1 (k * c0) (k * c1) = k * dflNum2 p0 p1 c0 c1 := by
  unfold dflNum2
  rw [Int.mul_add, Int.mul_left_comm p0 k c0, Int.mul_left_comm p1 k c1]

theorem tilde_bin_additive_gap (b1 b2 eps k1 k2 : Int) :
    tildeBin b2 eps k2 - tildeBin b1 eps k1 = (b2 - b1) + eps * (k2 - k1) := by
  unfold tildeBin
  have h1 : (b2 + eps * k2) - (b1 + eps * k1) = (b2 + eps * k2) + -(b1 + eps * k1) := Int.sub_eq_add_neg
  have h2 : b2 - b1 = b2 + -b1 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.mul_sub]
  have h3 : eps * k2 - eps * k1 = eps * k2 + -(eps * k1) := Int.sub_eq_add_neg
  rw [h3]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem proxy_scale_pos (w s : Int) (hw : 0 < w) (hs : 0 < s) :
    0 < 2 * s * w :=
  Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) hs) hw

theorem concrete_compander_check :
    tildeBin 1 2 3 = 7 ∧ scaledAnchor 4 7 1 = 24 := by
  decide

end CompanderDflSupport
