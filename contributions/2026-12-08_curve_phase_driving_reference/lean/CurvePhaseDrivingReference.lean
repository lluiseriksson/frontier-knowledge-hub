/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11451
  Kim et al. — Curve-Phase Automated Driving Lateral Reference
  (20 theorems, Init-only).
-/

namespace CurvePhaseDrivingReference

def curveTheta (kap s sIn : Int) : Int := kap * (s - sIn)

def maxTheta (kap sOut sIn : Int) : Int := kap * (sOut - sIn)

def latStep (ad x bd u ed k : Int) : Int := ad * x + bd * u + ed * k

theorem curveTheta_at_in (kap sIn : Int) : curveTheta kap sIn sIn = 0 := by
  unfold curveTheta
  rw [Int.sub_self, Int.mul_zero]

theorem curveTheta_nonneg {kap s sIn : Int} (hk : 0 <= kap) (hs : sIn <= s) :
    0 <= curveTheta kap s sIn :=
  Int.mul_nonneg hk (Int.sub_nonneg_of_le hs)

theorem curveTheta_le_max {kap s sIn sOut : Int} (hk : 0 <= kap) (hs : s <= sOut) :
    curveTheta kap s sIn <= maxTheta kap sOut sIn :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hs sIn) hk

theorem curveTheta_mono_s {kap s1 s2 sIn : Int} (hk : 0 <= kap) (hs : s1 <= s2) :
    curveTheta kap s1 sIn <= curveTheta kap s2 sIn :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hs sIn) hk

theorem curveTheta_shift (kap s sIn c : Int) :
    curveTheta kap (s + c) (sIn + c) = curveTheta kap s sIn := by
  unfold curveTheta
  rw [Int.add_sub_add_right s c sIn]

theorem curveTheta_diff (kap s1 s2 sIn : Int) :
    curveTheta kap s2 sIn - curveTheta kap s1 sIn = kap * (s2 - s1) := by
  unfold curveTheta
  rw [<- Int.mul_sub kap (s2 - sIn) (s1 - sIn)]
  have h1 : (s2 - sIn) - (s1 - sIn) = s2 - s1 := by
    rw [@Int.sub_eq_add_neg s2 sIn, @Int.sub_eq_add_neg s1 sIn]
    exact Int.add_sub_add_right s2 (-sIn) s1
  rw [h1]

theorem curveTheta_zero_kap (s sIn : Int) : curveTheta 0 s sIn = 0 := Int.zero_mul _

theorem maxTheta_nonneg {kap sOut sIn : Int} (hk : 0 <= kap) (hs : sIn <= sOut) :
    0 <= maxTheta kap sOut sIn :=
  curveTheta_nonneg hk hs

theorem latStep_zero_all (ad x bd ed : Int) : latStep ad x bd 0 ed 0 = ad * x := by
  unfold latStep
  rw [Int.mul_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem latStep_zero_x (ad bd u ed k : Int) : latStep ad 0 bd u ed k = bd * u + ed * k := by
  unfold latStep
  rw [Int.mul_zero, Int.zero_add]

theorem latStep_nonneg {ad x bd u ed k : Int}
    (h1 : 0 <= ad) (h2 : 0 <= x) (h3 : 0 <= bd) (h4 : 0 <= u) (h5 : 0 <= ed) (h6 : 0 <= k) :
    0 <= latStep ad x bd u ed k :=
  Int.add_nonneg (Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h3 h4)) (Int.mul_nonneg h5 h6)

theorem latStep_mono_x {ad x1 x2 bd u ed k : Int} (ha : 0 <= ad) (hx : x1 <= x2) :
    latStep ad x1 bd u ed k <= latStep ad x2 bd u ed k :=
  Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hx ha) _) _

theorem latStep_mono_u {ad x bd u1 u2 ed k : Int} (hb : 0 <= bd) (hu : u1 <= u2) :
    latStep ad x bd u1 ed k <= latStep ad x bd u2 ed k :=
  Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hu hb) _) _

theorem latStep_mono_k {ad x bd u ed k1 k2 : Int} (he : 0 <= ed) (hk : k1 <= k2) :
    latStep ad x bd u ed k1 <= latStep ad x bd u ed k2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hk he) _

theorem latStep_linear_u (ad x bd u1 u2 ed k : Int) :
    latStep ad x bd u1 ed k - latStep ad x bd u2 ed k = bd * (u1 - u2) := by
  unfold latStep
  rw [Int.add_sub_add_right (ad * x + bd * u1) (ed * k) (ad * x + bd * u2)]
  rw [Int.add_comm (ad * x) (bd * u1), Int.add_comm (ad * x) (bd * u2)]
  rw [Int.add_sub_add_right (bd * u1) (ad * x) (bd * u2), <- Int.mul_sub bd u1 u2]

theorem curveTheta_mono_kap {k1 k2 s sIn : Int} (hk : k1 <= k2) (hs : sIn <= s) :
    curveTheta k1 s sIn <= curveTheta k2 s sIn :=
  Int.mul_le_mul_of_nonneg_right hk (Int.sub_nonneg_of_le hs)

theorem curveTheta_sample0 : curveTheta 2 5 5 = 0 := rfl

theorem curveTheta_sample : curveTheta 2 8 3 = 10 := rfl

theorem maxTheta_sample : maxTheta 2 10 3 = 14 := rfl

theorem latStep_sample : latStep 2 3 4 1 5 2 = 20 := rfl

end CurvePhaseDrivingReference
