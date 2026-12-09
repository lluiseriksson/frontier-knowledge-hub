/-
  arXiv:2612.10845 — Kerr-Modified Three-Wave Resonant Plateau & Coupling Invariants
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace KerrThreeWavePlateau

def plateauMargin (aCoeff tKerr : Int) : Int := aCoeff - tKerr

def instabSum (d1 d2 : Int) : Int := d1 + d2

def groupVelProd (c1 c2 : Int) : Int := c1 * c2 * (c1 - c2)

def kerrShift (gCoeff ampSq : Int) : Int := gCoeff * ampSq

theorem plateauMargin_pos_of_lt {aCoeff tKerr : Int} (h : tKerr < aCoeff) :
    0 < plateauMargin aCoeff tKerr := Int.sub_pos.mpr h

theorem plateauMargin_nonpos_of_le {aCoeff tKerr : Int} (h : aCoeff <= tKerr) :
    plateauMargin aCoeff tKerr <= 0 := by
  unfold plateauMargin
  rw [@Int.sub_eq_add_neg aCoeff tKerr]
  have h1 := Int.add_le_add h (Int.neg_le_neg (Int.le_refl tKerr))
  rw [Int.add_right_neg] at h1
  exact h1

theorem plateauMargin_zero_self (a : Int) : plateauMargin a a = 0 := Int.sub_self a

theorem plateauMargin_mono_a {a1 a2 t : Int} (h : a1 <= a2) :
    plateauMargin a1 t <= plateauMargin a2 t := Int.sub_le_sub_right h t

theorem plateauMargin_anti_t {a t1 t2 : Int} (h : t1 <= t2) :
    plateauMargin a t2 <= plateauMargin a t1 := by
  unfold plateauMargin
  rw [@Int.sub_eq_add_neg a t2, @Int.sub_eq_add_neg a t1]
  exact Int.add_le_add_left (Int.neg_le_neg h) a

theorem plateauMargin_scale (k a t : Int) :
    plateauMargin (k * a) (k * t) = k * plateauMargin a t := (Int.mul_sub k a t).symm

theorem groupVelProd_zero_left (c2 : Int) : groupVelProd 0 c2 = 0 := by
  unfold groupVelProd
  rw [Int.zero_mul, Int.zero_mul]

theorem groupVelProd_zero_right (c1 : Int) : groupVelProd c1 0 = 0 := by
  unfold groupVelProd
  rw [Int.mul_zero, Int.zero_mul]

theorem groupVelProd_zero_diag (c : Int) : groupVelProd c c = 0 := by
  unfold groupVelProd
  rw [Int.sub_self, Int.mul_zero]

theorem groupVelProd_skew (c1 c2 : Int) : groupVelProd c2 c1 = -groupVelProd c1 c2 := by
  unfold groupVelProd
  have hsub : c2 - c1 = -(c1 - c2) := by
    rw [@Int.sub_eq_add_neg c2 c1, @Int.sub_eq_add_neg c1 c2, @Int.neg_add c1 (-c2), Int.neg_neg, Int.add_comm (-c1) c2]
  rw [hsub, Int.mul_comm c2 c1, Int.mul_neg]

theorem groupVelProd_neg (c1 c2 : Int) : groupVelProd (-c1) (-c2) = -groupVelProd c1 c2 := by
  unfold groupVelProd
  have hsub : -c1 - (-c2) = -(c1 - c2) := by
    rw [@Int.sub_eq_add_neg (-c1) (-c2), Int.neg_neg, @Int.sub_eq_add_neg c1 c2, @Int.neg_add c1 (-c2), Int.neg_neg]
  rw [Int.neg_mul_neg, hsub, Int.mul_neg]

theorem groupVelProd_scale (k c1 c2 : Int) :
    groupVelProd (k * c1) (k * c2) = k * k * k * groupVelProd c1 c2 := by
  unfold groupVelProd
  rw [<- Int.mul_sub k c1 c2]
  have h12 : (k * c1) * (k * c2) = k * k * (c1 * c2) := by
    rw [Int.mul_assoc k c1 (k * c2), Int.mul_comm c1 (k * c2), Int.mul_assoc k c2 c1, Int.mul_comm c2 c1, <- Int.mul_assoc k k (c1 * c2)]
  rw [h12, Int.mul_assoc (k * k) (c1 * c2) (k * (c1 - c2)), Int.mul_comm (c1 * c2) (k * (c1 - c2))]
  rw [Int.mul_assoc k (c1 - c2) (c1 * c2), <- Int.mul_assoc (k * k) k ((c1 - c2) * (c1 * c2))]
  rw [Int.mul_comm (c1 - c2) (c1 * c2)]

theorem kerrShift_nonneg {g a : Int} (hg : 0 <= g) (ha : 0 <= a) : 0 <= kerrShift g a :=
  Int.mul_nonneg hg ha

theorem kerrShift_zero_amp (g : Int) : kerrShift g 0 = 0 := Int.mul_zero g

theorem kerrShift_zero_g (a : Int) : kerrShift 0 a = 0 := Int.zero_mul a

theorem kerrShift_mono_amp {g a1 a2 : Int} (hg : 0 <= g) (ha : a1 <= a2) :
    kerrShift g a1 <= kerrShift g a2 := Int.mul_le_mul_of_nonneg_left ha hg

theorem kerrShift_scale (m g a : Int) : kerrShift (m * g) a = m * kerrShift g a :=
  Int.mul_assoc m g a

theorem instabSum_comm (d1 d2 : Int) : instabSum d1 d2 = instabSum d2 d1 := Int.add_comm d1 d2

theorem instabSum_nonpos {d1 d2 : Int} (h1 : d1 <= 0) (h2 : d2 <= 0) : instabSum d1 d2 <= 0 := by
  unfold instabSum
  have h := Int.add_le_add h1 h2
  rw [Int.add_zero] at h
  exact h

theorem instabSum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    instabSum a1 b1 <= instabSum a2 b2 := Int.add_le_add ha hb

end KerrThreeWavePlateau
