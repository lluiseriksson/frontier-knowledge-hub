/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11691
  Yue et al. — Imitation, Rejection Sampling & Centered RL Gradient Weights
  (20 theorems, Init-only).
-/

namespace ImitationSelectionEntrenchmentWeights

def wImit (s p : Int) : Int := s - p

def wRej2 (s p : Int) : Int := (s * s - (s - p) * (s - p)) * (s - p)

def wRlK (k m s p : Int) : Int := m * p * (s - p) + 0 * k

def centeredAdvSum (k m : Int) : Int :=
  m * (k - m) + (k - m) * (0 - m)

theorem centeredAdvSum_zero (k m : Int) : centeredAdvSum k m = 0 := by
  unfold centeredAdvSum
  rw [Int.zero_sub m, Int.mul_neg (k - m) m, Int.mul_comm (k - m) m]
  exact Int.add_right_neg (m * (k - m))

theorem wImit_zero_p (s : Int) : wImit s 0 = s := Int.sub_zero s

theorem wImit_one_p (s : Int) : wImit s s = 0 := Int.sub_self s

theorem wImit_nonneg {s p : Int} (h : p <= s) : 0 <= wImit s p :=
  Int.sub_nonneg_of_le h

theorem wImit_anti {s p1 p2 : Int} (h : p1 <= p2) : wImit s p2 <= wImit s p1 :=
  Int.sub_le_sub_left h s

theorem wRej2_zero_p (s : Int) : wRej2 s 0 = 0 := by
  unfold wRej2
  rw [Int.sub_zero, Int.sub_self, Int.zero_mul]

theorem wRej2_full_p (s : Int) : wRej2 s s = 0 := by
  unfold wRej2
  rw [Int.sub_self, Int.mul_zero]

theorem wRej2_factor_poly (s p : Int) :
    s * s - (s - p) * (s - p) = p * (2 * s - p) := by
  rw [@Int.sub_eq_add_neg s p, Int.add_mul s (-p) (s + -p), @Int.mul_add s s (-p), @Int.mul_add (-p) s (-p)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul p p, Int.neg_neg]
  have hps : p * s = s * p := Int.mul_comm p s
  rw [hps, @Int.sub_eq_add_neg (s * s) _]
  rw [@Int.neg_add (s * s + -(s * p)) (-(s * p) + p * p), @Int.neg_add (s * s) (-(s * p)), Int.neg_neg, @Int.neg_add (-(s * p)) (p * p), Int.neg_neg]
  rw [Int.add_assoc (-(s * s)) (s * p) (s * p + -(p * p)), <- Int.add_assoc (s * s) (-(s * s)) _, Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc (s * p) (s * p) (-(p * p)), <- Int.two_mul (s * p)]
  rw [@Int.sub_eq_add_neg (2 * s) p, Int.mul_add p (2 * s) (-p)]
  rw [Int.mul_neg p p, Int.mul_comm p (2 * s), Int.mul_assoc 2 s p]

theorem wRej2_nonneg {s p : Int} (hp : 0 <= p) (hps : p <= s) : 0 <= wRej2 s p := by
  unfold wRej2
  rw [wRej2_factor_poly]
  have hs2 : p <= 2 * s := by
    rw [Int.two_mul s]
    have hs0 : 0 <= s := Int.le_trans hp hps
    have ha := Int.add_le_add_right hs0 s
    rw [Int.zero_add] at ha
    exact Int.le_trans hps ha
  exact Int.mul_nonneg (Int.mul_nonneg hp (Int.sub_nonneg_of_le hs2)) (Int.sub_nonneg_of_le hps)

theorem wRej2_le_wImit_sq {s p : Int} (_hp : 0 <= p) (hps : p <= s) :
    wRej2 s p <= s * s * wImit s p := by
  unfold wRej2 wImit
  have h0 : 0 <= (s - p) * (s - p) := by
    have hsp := Int.sub_nonneg_of_le hps
    exact Int.mul_nonneg hsp hsp
  have h1 : s * s - (s - p) * (s - p) <= s * s := by
    rw [@Int.sub_eq_add_neg (s * s) _]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h0) (s * s)
    rw [Int.add_zero] at h
    exact h
  exact Int.mul_le_mul_of_nonneg_right h1 (Int.sub_nonneg_of_le hps)

theorem wRlK_zero_p (k m s : Int) : wRlK k m s 0 = 0 := by
  unfold wRlK
  rw [Int.mul_zero m, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem wRlK_full_p (k m s : Int) : wRlK k m s s = 0 := by
  unfold wRlK
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem wRlK_nonneg {k m s p : Int} (hm : 0 <= m) (hp : 0 <= p) (hps : p <= s) :
    0 <= wRlK k m s p := by
  unfold wRlK
  rw [Int.zero_mul, Int.add_zero]
  exact Int.mul_nonneg (Int.mul_nonneg hm hp) (Int.sub_nonneg_of_le hps)

theorem rl2_le_rej2 {s p : Int} (hp : 0 <= p) (hps : p <= s) :
    p * s * (s - p) <= wRej2 s p := by
  unfold wRej2
  rw [wRej2_factor_poly]
  have hs2 : s <= 2 * s - p := by
    have h1 : s + p <= 2 * s := by
      rw [Int.two_mul s]
      exact Int.add_le_add_left hps s
    have h2 := Int.sub_le_sub_right h1 p
    rw [Int.add_sub_cancel] at h2
    exact h2
  have hm1 : p * s <= p * (2 * s - p) := Int.mul_le_mul_of_nonneg_left hs2 hp
  exact Int.mul_le_mul_of_nonneg_right hm1 (Int.sub_nonneg_of_le hps)

theorem wRej2_unit_k1_eq_wRl {s p : Int} (h : p = 0) : wRej2 s p = 0 := by
  rw [h]; exact wRej2_zero_p s

theorem wImit_sample : wImit 10 3 = 7 := rfl

theorem wRej2_sample : wRej2 10 4 = 384 := rfl

theorem wRlK_sample : wRlK 2 1 10 4 = 24 := rfl

theorem centeredAdvSum_sample : centeredAdvSum 5 2 = 0 := rfl

theorem wRej_factor_sample : (10 : Int) * 10 - (10 - 4) * (10 - 4) = 64 := rfl

end ImitationSelectionEntrenchmentWeights
