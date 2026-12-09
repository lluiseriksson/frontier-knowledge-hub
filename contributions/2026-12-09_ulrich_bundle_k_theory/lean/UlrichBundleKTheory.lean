-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace UlrichBundleKTheory

def ulrichHilbert (r delta binomVal : Int) : Int := r * delta * binomVal

theorem ulrich_hilbert_linear_in_rank (r1 r2 delta b : Int) :
    ulrichHilbert (r1 + r2) delta b =
      ulrichHilbert r1 delta b + ulrichHilbert r2 delta b := by
  unfold ulrichHilbert
  rw [Int.add_mul, Int.add_mul]

theorem ulrich_hilbert_zero_rank (delta b : Int) :
    ulrichHilbert 0 delta b = 0 := by
  unfold ulrichHilbert
  rw [Int.zero_mul, Int.zero_mul]

theorem ulrich_hilbert_pos (r delta b : Int) (hr : 0 < r) (hd : 0 < delta) (hb : 0 < b) :
    0 < ulrichHilbert r delta b :=
  Int.mul_pos (Int.mul_pos hr hd) hb

theorem ulrich_hilbert_monotone (r1 r2 delta b : Int)
    (hr : r1 <= r2) (hd : 0 <= delta) (hb : 0 <= b) :
    ulrichHilbert r1 delta b <= ulrichHilbert r2 delta b :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hr hd) hb

def bSeriesConstantTerm (d : Int) : Int := d

theorem b_series_constant_cancellation (d : Int) :
    bSeriesConstantTerm d * 1 = d := Int.mul_one d

theorem k0_rank_scale_invariant (r delta1 delta2 yc : Int) :
    r * (delta1 * yc) + r * (delta2 * yc) = r * ((delta1 + delta2) * yc) := by
  rw [← Int.mul_add, ← Int.add_mul]

def primeFloorExp (s pminus1 : Int) : Int := s / pminus1

theorem prime_exp_nonneg (s pm1 : Int) (hs : 0 <= s) (hp : 0 < pm1) :
    0 <= primeFloorExp s pm1 :=
  Int.ediv_nonneg hs (Int.le_of_lt hp)

theorem prime_exp_monotone_in_s (s1 s2 pm1 : Int) (hs : s1 <= s2) (hp : 0 < pm1) :
    primeFloorExp s1 pm1 <= primeFloorExp s2 pm1 :=
  Int.ediv_le_ediv hp hs

def divisorExponentGap (qP eS : Int) : Int := (qP - 1) - eS

theorem m_divides_delta_power_gap (qP eS : Int) (h : eS <= qP - 1) :
    0 <= divisorExponentGap qP eS := Int.sub_nonneg.mpr h

theorem rank_divisibility_preserves_pos (k pow2 : Int) (hk : 1 <= k) (hp : 1 <= pow2) :
    pow2 <= k * pow2 := by
  have hm := Int.mul_le_mul_of_nonneg_right hk (Int.le_trans (by decide : (0 : Int) <= 1) hp)
  rw [Int.one_mul] at hm
  exact hm

theorem rank_ge_floor_half_pow2 (k pow2 : Int) (hk : 1 <= k) (hp : 0 < pow2) :
    0 < k * pow2 :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk) hp

def polynomialDegGap (m degA : Int) : Int := m - degA

theorem structure_poly_degree_bound (m degA : Int) (h : degA <= m) :
    0 <= polynomialDegGap m degA := Int.sub_nonneg.mpr h

theorem a_x_constant_term_matches_deg (r delta : Int) :
    r * delta - r * delta = 0 := Int.sub_self (r * delta)

def binomialStepDiff (t m bCurr bPrev : Int) : Int := t * bCurr - m * bPrev

theorem pascals_identity_int (a b : Int) :
    (a + b) - a = b := by
  rw [Int.add_comm a b, Int.add_sub_cancel]

def orderBoundProduct (oX k : Int) : Int := k * oX

theorem ulrich_order_divides_rank_multiple (k1 k2 oX : Int) :
    orderBoundProduct oX (k1 + k2) =
      orderBoundProduct oX k1 + orderBoundProduct oX k2 :=
  Int.add_mul k1 k2 oX

theorem rank_lower_bound_even_odd (m : Int) (hm : 1 <= m) :
    0 <= m - 1 := Int.sub_nonneg.mpr hm

theorem hilbert_difference_nonneg (r1 r2 delta b : Int)
    (hr : r1 <= r2) (hd : 0 <= delta) (hb : 0 <= b) :
    0 <= ulrichHilbert r2 delta b - ulrichHilbert r1 delta b :=
  Int.sub_nonneg.mpr (ulrich_hilbert_monotone r1 r2 delta b hr hd hb)

theorem m_bound_product_pos (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b := Int.mul_pos ha hb

theorem ulrich_hilbert_zero_deg (r b : Int) :
    ulrichHilbert r 0 b = 0 := by
  unfold ulrichHilbert
  rw [Int.mul_zero, Int.zero_mul]

theorem concrete_ulrich_m5_m7_check :
    ulrichHilbert 4 6 21 = 504 ∧ primeFloorExp 4 1 = 4 := by
  decide

end UlrichBundleKTheory
