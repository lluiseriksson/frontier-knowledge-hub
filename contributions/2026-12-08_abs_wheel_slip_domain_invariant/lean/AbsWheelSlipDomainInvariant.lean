/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11492
  Rodrigues & Oliveira — ABS Longitudinal Wheel Slip & Domain Invariance
  (20 theorems, Init-only).
-/

namespace AbsWheelSlipDomainInvariant

def slipNum (r2 x2 r1 x1 : Int) : Int := r2 * x2 - r1 * x1

def slipDen (r2 x2 : Int) : Int := r2 * x2

def distCap (b1 b2 : Int) : Int := b1 + b2

def normalForceNum (mg s1 m1 m10 d1 x1 : Int) : Int := mg + s1 * m1 + s1 * m10 + d1 * x1

theorem slipNum_pos {r2 x2 r1 x1 : Int} (h : r1 * x1 < r2 * x2) :
    0 < slipNum r2 x2 r1 x1 :=
  Int.sub_pos_of_lt h

theorem slipNum_lt_den {r2 x2 r1 x1 : Int} (h : 0 < r1 * x1) :
    slipNum r2 x2 r1 x1 < slipDen r2 x2 := by
  unfold slipNum slipDen
  rw [@Int.sub_eq_add_neg (r2 * x2) (r1 * x1)]
  have hn : -(r1 * x1) < 0 := Int.neg_neg_of_pos h
  have ha := Int.add_lt_add_left hn (r2 * x2)
  rw [Int.add_zero] at ha
  exact ha

theorem slipNum_nonneg {r2 x2 r1 x1 : Int} (h : r1 * x1 <= r2 * x2) :
    0 <= slipNum r2 x2 r1 x1 :=
  Int.sub_nonneg_of_le h

theorem slipNum_locked (r2 x2 : Int) : slipNum r2 x2 0 0 = slipDen r2 x2 := by
  unfold slipNum slipDen
  rw [Int.zero_mul, Int.sub_zero]

theorem slipNum_free_roll (a : Int) : slipNum a 1 a 1 = 0 := Int.sub_self (a * 1)

theorem slipNum_eq_zero_of_equal {r2 x2 r1 x1 : Int} (h : r1 * x1 = r2 * x2) :
    slipNum r2 x2 r1 x1 = 0 := by
  unfold slipNum
  rw [h, Int.sub_self]

theorem slipDen_pos {r2 x2 : Int} (hr : 0 < r2) (hx : 0 < x2) : 0 < slipDen r2 x2 :=
  Int.mul_pos hr hx

theorem slipNum_mono_x2 {r2 a b r1 x1 : Int} (hr : 0 <= r2) (h : a <= b) :
    slipNum r2 a r1 x1 <= slipNum r2 b r1 x1 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h hr) _

theorem slipNum_anti_x1 {r2 x2 r1 a b : Int} (hr : 0 <= r1) (h : a <= b) :
    slipNum r2 x2 r1 b <= slipNum r2 x2 r1 a :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h hr) _

theorem slip_complement_identity (r2 x2 r1 x1 : Int) :
    slipNum r2 x2 r1 x1 + r1 * x1 = slipDen r2 x2 :=
  Int.sub_add_cancel (r2 * x2) (r1 * x1)

theorem distCap_nonneg {b1 b2 : Int} (h1 : 0 <= b1) (h2 : 0 <= b2) :
    0 <= distCap b1 b2 :=
  Int.add_nonneg h1 h2

theorem distCap_symm (b1 b2 : Int) : distCap b1 b2 = distCap b2 b1 :=
  Int.add_comm b1 b2

theorem distCap_bound_m1 {m1 b1 b2 : Int} (h : m1 <= distCap b1 b2) :
    0 <= distCap b1 b2 - m1 :=
  Int.sub_nonneg_of_le h

theorem normalForceNum_pos {mg s1 m1 m10 d1 x1 : Int}
    (hmg : 0 < mg) (hs : 0 <= s1) (hm1 : 0 <= m1) (hm10 : 0 <= m10) (hd : 0 <= d1) (hx : 0 <= x1) :
    0 < normalForceNum mg s1 m1 m10 d1 x1 := by
  unfold normalForceNum
  have ha := Int.add_pos_of_pos_of_nonneg hmg (Int.mul_nonneg hs hm1)
  have hb := Int.add_pos_of_pos_of_nonneg ha (Int.mul_nonneg hs hm10)
  exact Int.add_pos_of_pos_of_nonneg hb (Int.mul_nonneg hd hx)

theorem normalForceNum_mono_m1 {mg s1 a b m10 d1 x1 : Int} (hs : 0 <= s1) (h : a <= b) :
    normalForceNum mg s1 a m10 d1 x1 <= normalForceNum mg s1 b m10 d1 x1 :=
  Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h hs) mg) _) _

theorem normalForceNum_zero_m1 (mg s1 m10 d1 x1 : Int) :
    normalForceNum mg s1 0 m10 d1 x1 = mg + s1 * m10 + d1 * x1 := by
  unfold normalForceNum
  rw [Int.mul_zero, Int.add_zero]

theorem normalForceNum_mono_mg {a b s1 m1 m10 d1 x1 : Int} (h : a <= b) :
    normalForceNum a s1 m1 m10 d1 x1 <= normalForceNum b s1 m1 m10 d1 x1 :=
  Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right h _) _) _

theorem slipNum_sample : slipNum 4 10 3 5 = 25 := rfl

theorem distCap_sample : distCap 3 7 = 10 := rfl

theorem normalForceNum_sample : normalForceNum 400 1 2 5 2 10 = 427 := rfl

end AbsWheelSlipDomainInvariant
