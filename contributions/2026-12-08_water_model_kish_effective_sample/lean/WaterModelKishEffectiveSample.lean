/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11592
  Zhao et al. — LLM agents refine a single-site water model
  (20 theorems, Init-only).
-/

namespace WaterModelKishEffectiveSample

def kishNum2 (a b : Int) : Int := (a + b) * (a + b)

def kishDen2 (a b : Int) : Int := 2 * (a * a + b * b)

def coordPos (nStar ni : Int) : Int :=
  if ni <= nStar then nStar - ni else 0

theorem wk_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem kish_two_gap (a b : Int) :
    kishDen2 a b - kishNum2 a b = (a - b) * (a - b) := by
  unfold kishDen2 kishNum2
  rw [@Int.sub_eq_add_neg a b]
  rw [Int.add_mul a (-b) (a + -b), @Int.mul_add a a (-b), @Int.mul_add (-b) a (-b)]
  rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul b b, Int.neg_neg]
  have hba : b * a = a * b := Int.mul_comm b a
  rw [hba, Int.two_mul]
  rw [Int.add_mul a b (a + b), @Int.mul_add a a b, @Int.mul_add b a b, hba]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b)]
  rw [<- Int.add_assoc (a * b) (a * b) (b * b), Int.add_comm (a * b + a * b) (b * b)]
  rw [<- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [@Int.sub_eq_add_neg ((a * a + b * b) + (a * a + b * b)) ((a * a + b * b) + (a * b + a * b))]
  rw [Int.neg_add, Int.add_assoc (a * a + b * b) (a * a + b * b) (-(a * a + b * b) + -(a * b + a * b))]
  rw [<- Int.add_assoc (a * a + b * b) (-(a * a + b * b)) (-(a * b + a * b)), Int.add_right_neg, Int.zero_add]
  rw [@Int.neg_add (a * b) (a * b)]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b)]
  rw [<- Int.add_assoc (-(a * b)) (-(a * b)) (b * b), Int.add_comm (-(a * b) + -(a * b)) (b * b)]
  rw [<- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]

theorem kish_num2_le_den2 (a b : Int) : kishNum2 a b <= kishDen2 a b := by
  have hg : 0 <= kishDen2 a b - kishNum2 a b := by
    rw [kish_two_gap]
    exact wk_sq_nonneg _
  exact Int.le_of_sub_nonneg hg

theorem kish_num2_nonneg (a b : Int) : 0 <= kishNum2 a b :=
  wk_sq_nonneg (a + b)

theorem kish_den2_nonneg (a b : Int) : 0 <= kishDen2 a b :=
  Int.mul_nonneg (by decide) (Int.add_nonneg (wk_sq_nonneg a) (wk_sq_nonneg b))

theorem kish_uniform_eq (w : Int) : kishNum2 w w = kishDen2 w w := by
  have hg := kish_two_gap w w
  rw [Int.sub_self, Int.mul_zero] at hg
  exact (Int.eq_of_sub_eq_zero hg).symm

theorem kish_comm (a b : Int) : kishNum2 a b = kishNum2 b a := by
  unfold kishNum2
  rw [Int.add_comm a b]

theorem kish_den2_comm (a b : Int) : kishDen2 a b = kishDen2 b a := by
  unfold kishDen2
  rw [Int.add_comm (a * a) (b * b)]

theorem kish_single_lower (a : Int) : a * a <= kishDen2 a 0 := by
  unfold kishDen2
  rw [Int.mul_zero, Int.add_zero, Int.two_mul]
  have hnn : 0 <= a * a := wk_sq_nonneg a
  have h := Int.add_le_add_left hnn (a * a)
  rw [Int.add_zero] at h
  exact h

theorem kish_zero_both : kishDen2 0 0 = 0 := rfl

theorem coordPos_nonneg (ns ni : Int) : 0 <= coordPos ns ni := by
  unfold coordPos
  split
  · next h => exact Int.sub_nonneg_of_le h
  · exact Int.le_refl 0

theorem coordPos_zero_when_ge {ns ni : Int} (h : ns < ni) : coordPos ns ni = 0 := by
  unfold coordPos
  split
  · next hle => exact absurd h (Int.not_lt_of_ge hle)
  · rfl

theorem coordPos_at_star (ns : Int) : coordPos ns ns = 0 := by
  unfold coordPos
  split
  · exact Int.sub_self ns
  · next hn => exact absurd (Int.le_refl ns) hn

theorem coordPos_le_star {ns ni : Int} (hni : 0 <= ni) (hns : 0 <= ns) :
    coordPos ns ni <= ns := by
  unfold coordPos
  split
  · next _ =>
    have h := Int.sub_le_sub_left hni ns
    rw [Int.sub_zero] at h
    exact h
  · exact hns

theorem coordPos_anti {ns n1 n2 : Int} (h : n1 <= n2) :
    coordPos ns n2 <= coordPos ns n1 := by
  unfold coordPos
  split
  · next h2 =>
    have h1 : n1 <= ns := Int.le_trans h h2
    split
    · exact Int.sub_le_sub_left h ns
    · next hn1 => exact absurd h1 hn1
  · next _ =>
    split
    · next h1 => exact Int.sub_nonneg_of_le h1
    · exact Int.le_refl 0

theorem coordPos_pow4_nonneg (ns ni : Int) :
    0 <= (coordPos ns ni * coordPos ns ni) * (coordPos ns ni * coordPos ns ni) :=
  wk_sq_nonneg (coordPos ns ni * coordPos ns ni)

theorem kish_sample_uniform : kishNum2 3 3 = kishDen2 3 3 := rfl

theorem kish_sample_gap : kishDen2 5 1 - kishNum2 5 1 = 16 := rfl

theorem coordPos_sample_under : coordPos 4 1 = 3 := rfl

theorem coordPos_sample_over : coordPos 4 6 = 0 := rfl

end WaterModelKishEffectiveSample
