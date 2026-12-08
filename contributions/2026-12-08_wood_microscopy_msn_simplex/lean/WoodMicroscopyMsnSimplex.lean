/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11327
  Yamaguchi et al. — Masked Siamese Prototype Simplex & Balanced Accuracy
  (20 theorems, Init-only).
-/

namespace WoodMicroscopyMsnSimplex

def pool2 (a b : Int) : Int := a + b

def speciesErr (tot hits : Int) : Int := tot - hits

def msnQuadReg (p1 p2 : Int) : Int := (p1 - p2) * (p1 - p2)

theorem wms_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem pool2_comm (a b : Int) : pool2 a b = pool2 b a := Int.add_comm a b

theorem pool2_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= pool2 a b :=
  Int.add_nonneg ha hb

theorem pool2_uniform (u : Int) : pool2 u u = 2 * u := (Int.two_mul u).symm

theorem pool2_ge_left {a b : Int} (hb : 0 <= b) : a <= pool2 a b := by
  have h := Int.add_le_add_left hb a
  rw [Int.add_zero] at h
  exact h

theorem pool2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    pool2 a1 b1 <= pool2 a2 b2 := Int.add_le_add ha hb

theorem speciesErr_nonneg {tot hits : Int} (h : hits <= tot) : 0 <= speciesErr tot hits :=
  Int.sub_nonneg_of_le h

theorem speciesErr_perfect (tot : Int) : speciesErr tot tot = 0 := Int.sub_self tot

theorem speciesErr_zero_hits (tot : Int) : speciesErr tot 0 = tot := Int.sub_zero tot

theorem speciesErr_mono_tot {t1 t2 hits : Int} (h : t1 <= t2) :
    speciesErr t1 hits <= speciesErr t2 hits := Int.sub_le_sub_right h hits

theorem speciesErr_anti_hits {tot h1 h2 : Int} (h : h1 <= h2) :
    speciesErr tot h2 <= speciesErr tot h1 := Int.sub_le_sub_left h tot

theorem msnQuadReg_nonneg (p1 p2 : Int) : 0 <= msnQuadReg p1 p2 := wms_sq_nonneg (p1 - p2)

theorem msnQuadReg_uniform (u : Int) : msnQuadReg u u = 0 := by
  unfold msnQuadReg
  rw [Int.sub_self, Int.mul_zero]

theorem msnQuadReg_symm (p1 p2 : Int) : msnQuadReg p1 p2 = msnQuadReg p2 p1 := by
  unfold msnQuadReg
  rw [<- Int.neg_sub p2 p1, Int.neg_mul_neg]

theorem msnQuadReg_shift (p1 p2 c : Int) : msnQuadReg (p1 + c) (p2 + c) = msnQuadReg p1 p2 := by
  unfold msnQuadReg
  rw [Int.add_sub_add_right]

theorem msnQuadReg_even (p1 p2 : Int) : msnQuadReg (-p1) (-p2) = msnQuadReg p1 p2 := by
  unfold msnQuadReg
  have h : -p1 - -p2 = -(p1 - p2) := by
    rw [@Int.sub_eq_add_neg (-p1) (-p2), Int.neg_neg, @Int.neg_sub p1 p2]
    rw [@Int.sub_eq_add_neg p2 p1, Int.add_comm p2 (-p1)]
  rw [h, Int.neg_mul_neg]

theorem pool2_sample : pool2 3 5 = 8 := rfl

theorem speciesErr_sample : speciesErr 10 8 = 2 := rfl

theorem msnQuadReg_sample : msnQuadReg 4 7 = 9 := rfl

theorem msnQuadReg_uniform_sample : msnQuadReg 5 5 = 0 := rfl

end WoodMicroscopyMsnSimplex
