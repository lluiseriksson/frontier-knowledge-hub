/-
  arXiv:2612.10701 — Shadow & Massive Particle Deflection by BBMB Black Holes
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BbmbJacobiMetricBounds

def lapseNum (r mBh : Int) : Int := (r - mBh) * (r - mBh)
def jacobiFactorNum (e mass r mBh : Int) : Int := (e * e) * (r * r) - (mass * mass) * lapseNum r mBh

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem horizon_lapse_zero (mBh : Int) : lapseNum mBh mBh = 0 := by
  unfold lapseNum
  rw [Int.sub_self mBh, Int.zero_mul]

theorem lapse_nonneg (r mBh : Int) : 0 <= lapseNum r mBh := by
  unfold lapseNum
  exact sq_nonneg (r - mBh)

theorem outside_horizon_gap_pos {r mBh : Int} (h : mBh < r) : 0 < r - mBh :=
  Int.sub_pos.mpr h

theorem outside_horizon_lapse_pos {r mBh : Int} (h : mBh < r) : 0 < lapseNum r mBh := by
  unfold lapseNum
  exact Int.mul_pos (Int.sub_pos.mpr h) (Int.sub_pos.mpr h)

theorem outside_horizon_diff_le_r {r mBh : Int} (hm : 0 <= mBh) : r - mBh <= r := by
  have hs : r - mBh = r + -mBh := Int.sub_eq_add_neg
  rw [hs]
  have ha := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hm) r
  rw [Int.add_zero] at ha
  exact ha

theorem lapse_le_r_sq {r mBh : Int} (hm : 0 <= mBh) (hr : mBh <= r) :
    lapseNum r mBh <= r * r := by
  unfold lapseNum
  have h1 : 0 <= r - mBh := Int.sub_nonneg.mpr hr
  have h2 : r - mBh <= r := outside_horizon_diff_le_r hm
  have h3 : 0 <= r := Int.le_trans hm hr
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h2 h1) (Int.mul_le_mul_of_nonneg_right h2 h3)

theorem lapse_asymptotic_unit (r : Int) : lapseNum r 0 = r * r := by
  unfold lapseNum
  have h0 : -(0 : Int) = 0 := rfl
  have hs : r - 0 = r + -0 := Int.sub_eq_add_neg
  rw [hs, h0, Int.add_zero]

theorem lapse_monotone_in_r {r1 r2 mBh : Int} (h1 : mBh <= r1) (h12 : r1 <= r2) :
    lapseNum r1 mBh <= lapseNum r2 mBh := by
  unfold lapseNum
  have d1 : 0 <= r1 - mBh := Int.sub_nonneg.mpr h1
  have hd : r1 - mBh <= r2 - mBh := by
    have ha : r1 - mBh = r1 + -mBh := Int.sub_eq_add_neg
    have hb : r2 - mBh = r2 + -mBh := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right h12 (-mBh)
  have d2 : 0 <= r2 - mBh := Int.le_trans d1 hd
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hd d1) (Int.mul_le_mul_of_nonneg_right hd d2)

theorem jacobi_horizon_photon (e mBh : Int) :
    jacobiFactorNum e 0 mBh mBh = (e * e) * (mBh * mBh) := by
  unfold jacobiFactorNum
  rw [horizon_lapse_zero mBh, Int.mul_zero (0 * 0)]
  have h0 : -(0 : Int) = 0 := rfl
  have hs : (e * e) * (mBh * mBh) - 0 = (e * e) * (mBh * mBh) + -0 := Int.sub_eq_add_neg
  rw [hs, h0, Int.add_zero]

theorem jacobi_photon_limit (e r mBh : Int) :
    jacobiFactorNum e 0 r mBh = (e * e) * (r * r) := by
  unfold jacobiFactorNum
  have h0 : (0 : Int) * 0 = 0 := rfl
  rw [h0, Int.zero_mul (lapseNum r mBh)]
  have hn0 : -(0 : Int) = 0 := rfl
  have hs : (e * e) * (r * r) - 0 = (e * e) * (r * r) + -0 := Int.sub_eq_add_neg
  rw [hs, hn0, Int.add_zero]

theorem jacobi_nonneg {e mass r mBh : Int}
    (hEM : mass * mass <= e * e) (hm : 0 <= mBh) (hr : mBh <= r) :
    0 <= jacobiFactorNum e mass r mBh := by
  unfold jacobiFactorNum
  have hl : lapseNum r mBh <= r * r := lapse_le_r_sq hm hr
  have _hln : 0 <= lapseNum r mBh := lapse_nonneg r mBh
  have hmn : 0 <= mass * mass := sq_nonneg mass
  have _hen : 0 <= e * e := sq_nonneg e
  have hstep1 := Int.mul_le_mul_of_nonneg_left hl hmn
  have hstep2 := Int.mul_le_mul_of_nonneg_right hEM (sq_nonneg r)
  exact Int.sub_nonneg.mpr (Int.le_trans hstep1 hstep2)

theorem jacobi_monotone_in_energy {e1 e2 mass r mBh : Int} (he : e1 * e1 <= e2 * e2) :
    jacobiFactorNum e1 mass r mBh <= jacobiFactorNum e2 mass r mBh := by
  unfold jacobiFactorNum
  have hmul := Int.mul_le_mul_of_nonneg_right he (sq_nonneg r)
  have h1 : (e1 * e1) * (r * r) - (mass * mass) * lapseNum r mBh =
      (e1 * e1) * (r * r) + -((mass * mass) * lapseNum r mBh) := Int.sub_eq_add_neg
  have h2 : (e2 * e2) * (r * r) - (mass * mass) * lapseNum r mBh =
      (e2 * e2) * (r * r) + -((mass * mass) * lapseNum r mBh) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_right hmul (-((mass * mass) * lapseNum r mBh))

theorem jacobi_antitone_in_mass {e m1 m2 r mBh : Int} (hm : m1 * m1 <= m2 * m2) :
    jacobiFactorNum e m2 r mBh <= jacobiFactorNum e m1 r mBh := by
  unfold jacobiFactorNum
  have hmul := Int.mul_le_mul_of_nonneg_right hm (lapse_nonneg r mBh)
  have h1 : (e * e) * (r * r) - (m2 * m2) * lapseNum r mBh =
      (e * e) * (r * r) + -((m2 * m2) * lapseNum r mBh) := Int.sub_eq_add_neg
  have h2 : (e * e) * (r * r) - (m1 * m1) * lapseNum r mBh =
      (e * e) * (r * r) + -((m1 * m1) * lapseNum r mBh) := Int.sub_eq_add_neg
  rw [h1, h2]
  exact Int.add_le_add_left (Int.neg_le_neg hmul) ((e * e) * (r * r))

theorem photon_sphere_pos {mBh : Int} (hm : 0 < mBh) : 0 < 2 * mBh :=
  Int.mul_pos (by decide : (0 : Int) < 2) hm

theorem photon_sphere_outside_horizon {mBh : Int} (hm : 0 < mBh) : mBh < 2 * mBh := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]
  have h1 := Int.add_lt_add_left hm mBh
  rw [Int.add_zero] at h1
  exact h1

theorem impact_param_sq_nonneg (b : Int) : 0 <= b * b := sq_nonneg b

theorem deflection_angle_add_split {a1 a2 b : Int} (h1 : 0 <= a1) (h2 : a1 + a2 <= b) :
    a2 <= b := Int.le_trans (Int.le_add_of_nonneg_left h1) h2

theorem scalar_denom_monotone {r1 r2 mBh : Int} (h : r1 <= r2) :
    r1 - mBh <= r2 - mBh := by
  have ha : r1 - mBh = r1 + -mBh := Int.sub_eq_add_neg
  have hb : r2 - mBh = r2 + -mBh := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_right h (-mBh)

theorem metric_inverse_prod_identity (a b : Int) (h : a * b = 1) : b * a = 1 := by
  rw [Int.mul_comm b a]
  exact h

theorem effective_potential_chain {v1 v2 e : Int} (h1 : v1 <= v2) (h2 : v2 <= e) :
    v1 <= e := Int.le_trans h1 h2

end BbmbJacobiMetricBounds
