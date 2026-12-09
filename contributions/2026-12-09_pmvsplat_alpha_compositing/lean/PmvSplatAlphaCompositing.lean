/-
  arXiv:2612.10824 — 3DGS Volumetric Transmittance Conservation & Color Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PmvSplatAlphaCompositing

def nextTrans (t a : Int) : Int := t * (1 - a)

def splatWeight (t a : Int) : Int := a * t

def remMass (t a : Int) : Int := splatWeight t a + nextTrans t a

def colorBlend2 (c1 w1 c2 w2 : Int) : Int := c1 * w1 + c2 * w2

theorem remMass_conserves (t a : Int) : remMass t a = t := by
  unfold remMass splatWeight nextTrans
  rw [Int.mul_sub t 1 a, Int.mul_one, Int.mul_comm a t]
  rw [@Int.sub_eq_add_neg t (t * a), <- Int.add_assoc (t * a) t (-(t * a))]
  rw [Int.add_comm (t * a) t, Int.add_assoc t (t * a) (-(t * a)), Int.add_right_neg, Int.add_zero]

theorem remMass_two_steps (t a1 a2 : Int) :
    splatWeight t a1 + (splatWeight (nextTrans t a1) a2 + nextTrans (nextTrans t a1) a2) = t := by
  have h2 : splatWeight (nextTrans t a1) a2 + nextTrans (nextTrans t a1) a2 = nextTrans t a1 :=
    remMass_conserves (nextTrans t a1) a2
  rw [h2]
  exact remMass_conserves t a1

theorem nextTrans_nonneg {t a : Int} (ht : 0 <= t) (ha : a <= 1) : 0 <= nextTrans t a :=
  Int.mul_nonneg ht (Int.sub_nonneg_of_le ha)

theorem nextTrans_le_curr {t a : Int} (ht : 0 <= t) (ha0 : 0 <= a) : nextTrans t a <= t := by
  unfold nextTrans
  have h1a : 1 - a <= 1 := by
    rw [@Int.sub_eq_add_neg 1 a]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg ha0) 1
    rw [Int.add_zero] at h
    exact h
  have hmul := Int.mul_le_mul_of_nonneg_left h1a ht
  rw [Int.mul_one] at hmul
  exact hmul

theorem nextTrans_zero_opacity (t : Int) : nextTrans t 0 = t := by
  unfold nextTrans
  rw [Int.sub_zero, Int.mul_one]

theorem nextTrans_full_opacity (t : Int) : nextTrans t 1 = 0 := by
  unfold nextTrans
  rw [Int.sub_self, Int.mul_zero]

theorem nextTrans_mono_t {t1 t2 a : Int} (ha : a <= 1) (ht : t1 <= t2) :
    nextTrans t1 a <= nextTrans t2 a :=
  Int.mul_le_mul_of_nonneg_right ht (Int.sub_nonneg_of_le ha)

theorem nextTrans_anti_a {t a1 a2 : Int} (ht : 0 <= t) (ha : a1 <= a2) :
    nextTrans t a2 <= nextTrans t a1 := by
  unfold nextTrans
  have h1a : 1 - a2 <= 1 - a1 := by
    rw [@Int.sub_eq_add_neg 1 a2, @Int.sub_eq_add_neg 1 a1]
    exact Int.add_le_add_left (Int.neg_le_neg ha) 1
  exact Int.mul_le_mul_of_nonneg_left h1a ht

theorem splatWeight_nonneg {t a : Int} (ht : 0 <= t) (ha : 0 <= a) : 0 <= splatWeight t a :=
  Int.mul_nonneg ha ht

theorem splatWeight_le_trans {t a : Int} (ht : 0 <= t) (ha : a <= 1) : splatWeight t a <= t := by
  unfold splatWeight
  have h := Int.mul_le_mul_of_nonneg_right ha ht
  rw [Int.one_mul] at h
  exact h

theorem splatWeight_zero_opacity (t : Int) : splatWeight t 0 = 0 := Int.zero_mul t

theorem splatWeight_full_opacity (t : Int) : splatWeight t 1 = t := Int.one_mul t

theorem splatWeight_mono_a {t a1 a2 : Int} (ht : 0 <= t) (ha : a1 <= a2) :
    splatWeight t a1 <= splatWeight t a2 := Int.mul_le_mul_of_nonneg_right ha ht

theorem colorBlend2_nonneg {c1 w1 c2 w2 : Int} (hc1 : 0 <= c1) (hw1 : 0 <= w1) (hc2 : 0 <= c2) (hw2 : 0 <= w2) :
    0 <= colorBlend2 c1 w1 c2 w2 :=
  Int.add_nonneg (Int.mul_nonneg hc1 hw1) (Int.mul_nonneg hc2 hw2)

theorem colorBlend2_le_max {cMax c1 w1 c2 w2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : c1 <= cMax) (h2 : c2 <= cMax) :
    colorBlend2 c1 w1 c2 w2 <= cMax * (w1 + w2) := by
  unfold colorBlend2
  rw [Int.mul_add cMax w1 w2]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hw1) (Int.mul_le_mul_of_nonneg_right h2 hw2)

theorem colorBlend2_ge_min {cMin c1 w1 c2 w2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : cMin <= c1) (h2 : cMin <= c2) :
    cMin * (w1 + w2) <= colorBlend2 c1 w1 c2 w2 := by
  unfold colorBlend2
  rw [Int.mul_add cMin w1 w2]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right h1 hw1) (Int.mul_le_mul_of_nonneg_right h2 hw2)

theorem colorBlend2_comm (c1 w1 c2 w2 : Int) :
    colorBlend2 c1 w1 c2 w2 = colorBlend2 c2 w2 c1 w1 := Int.add_comm (c1 * w1) (c2 * w2)

theorem colorBlend2_zero_weights (c1 c2 : Int) : colorBlend2 c1 0 c2 0 = 0 := by
  unfold colorBlend2
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem colorBlend2_scale_colors (k c1 w1 c2 w2 : Int) :
    colorBlend2 (k * c1) w1 (k * c2) w2 = k * colorBlend2 c1 w1 c2 w2 := by
  unfold colorBlend2
  rw [Int.mul_assoc k c1 w1, Int.mul_assoc k c2 w2, <- Int.mul_add k (c1 * w1) (c2 * w2)]

theorem splat_sum_plus_tail_pos {t : Int} (ht : 0 < t) (a1 a2 : Int) :
    0 < splatWeight t a1 + (splatWeight (nextTrans t a1) a2 + nextTrans (nextTrans t a1) a2) := by
  rw [remMass_two_steps]
  exact ht

end PmvSplatAlphaCompositing
