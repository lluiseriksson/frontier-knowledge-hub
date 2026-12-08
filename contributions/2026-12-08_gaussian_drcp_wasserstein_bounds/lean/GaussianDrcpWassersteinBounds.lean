/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11482
  Cai, Chen & Khisti — Gaussian Rate-Distortion-Perception & W2 Bounds
  (20 theorems, Init-only).
-/

namespace GaussianDrcpWassersteinBounds

def w2Sq (sX sHat : Int) : Int := (sX - sHat) * (sX - sHat)

def dStd (s : Int) (gam : Int) : Int := s * s - gam * gam

def dPerfect (s : Int) (gam : Int) : Int := 2 * s * (s - gam)

theorem gd_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem w2Sq_nonneg (sX sHat : Int) : 0 <= w2Sq sX sHat := gd_sq_nonneg _

theorem w2Sq_exact (s : Int) : w2Sq s s = 0 := by
  unfold w2Sq
  rw [Int.sub_self, Int.mul_zero]

theorem w2Sq_symm (a b : Int) : w2Sq a b = w2Sq b a := by
  unfold w2Sq
  rw [<- Int.neg_mul_neg (a - b) (a - b), Int.neg_sub]

theorem dStd_factor (s gam : Int) :
    dStd s gam = (s - gam) * (s + gam) := by
  unfold dStd
  rw [Int.sub_mul s gam (s + gam), @Int.mul_add s s gam, @Int.mul_add gam s gam]
  rw [Int.mul_comm gam s, @Int.sub_eq_add_neg (s * s + s * gam) (s * gam + gam * gam)]
  rw [@Int.neg_add (s * gam) (gam * gam), Int.add_assoc (s * s) (s * gam) (-(s * gam) + -(gam * gam))]
  rw [<- Int.add_assoc (s * gam) (-(s * gam)) (-(gam * gam)), Int.add_right_neg, Int.zero_add]
  exact (@Int.sub_eq_add_neg (s * s) (gam * gam)).symm

theorem dStd_nonneg {s gam : Int} (hg : 0 <= gam) (hgs : gam <= s) :
    0 <= dStd s gam := by
  rw [dStd_factor]
  have hs0 : 0 <= s := Int.le_trans hg hgs
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hgs) (Int.add_nonneg hs0 hg)

theorem dPerfect_nonneg {s gam : Int} (hs : 0 <= s) (hgs : gam <= s) :
    0 <= dPerfect s gam :=
  Int.mul_nonneg (Int.mul_nonneg (by decide) hs) (Int.sub_nonneg_of_le hgs)

theorem dStd_le_dPerfect {s gam : Int} (hg : 0 <= gam) (hgs : gam <= s) :
    dStd s gam <= dPerfect s gam := by
  rw [dStd_factor]
  unfold dPerfect
  have h1 : s + gam <= 2 * s := by
    rw [Int.two_mul s]
    exact Int.add_le_add_left hgs s
  have h2 := Int.mul_le_mul_of_nonneg_left h1 (Int.sub_nonneg_of_le hgs)
  rw [Int.mul_comm (s - gam) (2 * s)] at h2
  have _ := hg
  exact h2

theorem dPerfect_le_two_dStd {s gam : Int} (hg : 0 <= gam) (hgs : gam <= s) :
    dPerfect s gam <= 2 * dStd s gam := by
  rw [dStd_factor]
  unfold dPerfect
  have hs0 : 0 <= s := Int.le_trans hg hgs
  have h1 : s <= s + gam := by
    have ha := Int.add_le_add_left hg s
    rw [Int.add_zero] at ha
    exact ha
  have h3 : (2 * s) * (s - gam) <= (2 * (s + gam)) * (s - gam) :=
    Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) <= 2)) (Int.sub_nonneg_of_le hgs)
  rw [Int.mul_assoc 2 (s + gam) (s - gam), Int.mul_comm (s + gam) (s - gam)] at h3
  have _ := hs0
  exact h3

theorem dPerfect_zero_gam (s : Int) : dPerfect s 0 = 2 * s * s := by
  unfold dPerfect
  rw [Int.sub_zero]

theorem dPerfect_at_s (s : Int) : dPerfect s s = 0 := by
  unfold dPerfect
  rw [Int.sub_self, Int.mul_zero]

theorem dStd_at_s (s : Int) : dStd s s = 0 := by
  unfold dStd
  exact Int.sub_self _

theorem dStd_anti_gam {s g1 g2 : Int} (h1 : 0 <= g1) (h12 : g1 <= g2) :
    dStd s g2 <= dStd s g1 := by
  unfold dStd
  have hs : g1 * g1 <= g2 * g2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left h12 h1) (Int.mul_le_mul_of_nonneg_right h12 (Int.le_trans h1 h12))
  exact Int.sub_le_sub_left hs (s * s)

theorem dPerfect_anti_gam {s g1 g2 : Int} (hs : 0 <= s) (h12 : g1 <= g2) :
    dPerfect s g2 <= dPerfect s g1 :=
  Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left h12 s) (Int.mul_nonneg (by decide) hs)

theorem w2Sq_shift (a b c : Int) : w2Sq (a + c) (b + c) = w2Sq a b := by
  unfold w2Sq
  rw [Int.add_sub_add_right a c b]

theorem w2Sq_scale_two (a b : Int) : w2Sq (2 * a) (2 * b) = 4 * w2Sq a b := by
  unfold w2Sq
  rw [<- Int.mul_sub 2 a b, Int.mul_assoc 2 (a - b) (2 * (a - b))]
  rw [Int.mul_comm (a - b) (2 * (a - b)), Int.mul_assoc 2 (a - b) (a - b)]
  rw [<- Int.mul_assoc 2 2 ((a - b) * (a - b))]
  rfl

theorem dStd_zero_s (gam : Int) : dStd 0 gam = -(gam * gam) := by
  unfold dStd
  rw [Int.mul_zero, Int.zero_sub]

theorem w2Sq_sample : w2Sq 5 2 = 9 := rfl

theorem dStd_sample : dStd 5 3 = 16 := rfl

theorem dPerfect_sample : dPerfect 5 3 = 20 := rfl

end GaussianDrcpWassersteinBounds
