/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11134
  Hu, Tong, Yuan & Zhang — AHD Surrogate Ranking Bias Split & Cholesky Residual Variance
  (20 theorems, Init-only).
-/

namespace AhdHeuristicErrorSplit

def optGap (f0 fStar : Int) : Int := f0 - fStar

def rankTilde (fa0 fb0 : Int) : Int := fa0 - fb0

def cholResid (sHH wSq : Int) : Int := sHH - wSq

theorem optGap_nonneg {f0 fStar : Int} (h : fStar <= f0) : 0 <= optGap f0 fStar :=
  Int.sub_nonneg_of_le h

theorem optGap_exact (fStar : Int) : optGap fStar fStar = 0 := by
  unfold optGap
  exact Int.sub_self fStar

theorem optGap_mono_f0 {a1 a2 fStar : Int} (ha : a1 <= a2) : optGap a1 fStar <= optGap a2 fStar := by
  unfold optGap
  exact Int.sub_le_sub_right ha fStar

theorem optGap_anti_star {f0 b1 b2 : Int} (hb : b1 <= b2) : optGap f0 b2 <= optGap f0 b1 := by
  unfold optGap
  exact Int.sub_le_sub_left hb f0

theorem optGap_shift (f0 fStar c : Int) : optGap (f0 + c) (fStar + c) = optGap f0 fStar := by
  unfold optGap
  exact Int.add_sub_add_right f0 c fStar

theorem rankTilde_eq_star_plus_bias (fa0 faStar fb0 fbStar : Int) :
    rankTilde fa0 fb0 = rankTilde faStar fbStar + (optGap fa0 faStar - optGap fb0 fbStar) := by
  unfold rankTilde optGap
  rw [@Int.sub_eq_add_neg (fa0 - faStar) (fb0 - fbStar), @Int.neg_sub fb0 fbStar]
  rw [@Int.sub_eq_add_neg fa0 faStar, @Int.sub_eq_add_neg fbStar fb0, @Int.sub_eq_add_neg faStar fbStar]
  rw [Int.add_comm fbStar (-fb0), Int.add_assoc fa0 (-faStar) (-fb0 + fbStar)]
  rw [<- Int.add_assoc (-faStar) (-fb0) fbStar, Int.add_comm (-faStar) (-fb0), Int.add_assoc (-fb0) (-faStar) fbStar]
  rw [<- Int.add_assoc fa0 (-fb0) (-faStar + fbStar)]
  rw [Int.add_comm (fa0 + -fb0) (-faStar + fbStar)]
  rw [<- Int.add_assoc (faStar + -fbStar) (-faStar + fbStar) (fa0 + -fb0)]
  have hzero : (faStar + -fbStar) + (-faStar + fbStar) = 0 := by
    rw [Int.add_assoc faStar (-fbStar) (-faStar + fbStar), Int.add_comm (-fbStar) (-faStar + fbStar)]
    rw [Int.add_assoc (-faStar) fbStar (-fbStar), Int.add_right_neg, Int.add_zero, Int.add_right_neg]
  rw [hzero, Int.zero_add, <- @Int.sub_eq_add_neg fa0 fb0]

theorem rankTilde_unbiased_match (fa0 fb0 eps : Int) :
    rankTilde (fa0 + eps) (fb0 + eps) = rankTilde fa0 fb0 := by
  unfold rankTilde
  exact Int.add_sub_add_right fa0 eps fb0

theorem rankTilde_antisym (fa0 fb0 : Int) : rankTilde fb0 fa0 = -(rankTilde fa0 fb0) := by
  unfold rankTilde
  exact (Int.neg_sub fa0 fb0).symm

theorem rankTilde_trans (a b c : Int) : rankTilde a b + rankTilde b c = rankTilde a c := by
  unfold rankTilde
  rw [Int.add_comm (a - b) (b - c), @Int.sub_eq_add_neg b c, @Int.sub_eq_add_neg a b]
  rw [Int.add_assoc b (-c) (a + -b)]
  rw [Int.add_comm (-c) (a + -b)]
  rw [<- Int.add_assoc b (a + -b) (-c), Int.add_comm a (-b), <- Int.add_assoc b (-b) a]
  rw [Int.add_right_neg, Int.zero_add, <- @Int.sub_eq_add_neg a c]

theorem rankTilde_scale (k a b : Int) : rankTilde (k * a) (k * b) = k * rankTilde a b := by
  unfold rankTilde
  exact (Int.mul_sub k a b).symm

theorem cholResid_le_self {sHH wSq : Int} (hw : 0 <= wSq) : cholResid sHH wSq <= sHH := by
  unfold cholResid
  have h1 := Int.sub_le_sub_left hw sHH
  rw [Int.sub_zero] at h1
  exact h1

theorem cholResid_nonneg {sHH wSq : Int} (hw : wSq <= sHH) : 0 <= cholResid sHH wSq :=
  Int.sub_nonneg_of_le hw

theorem cholResid_orthog (sHH : Int) : cholResid sHH 0 = sHH := by
  unfold cholResid
  exact Int.sub_zero sHH

theorem cholResid_collinear (sHH : Int) : cholResid sHH sHH = 0 := by
  unfold cholResid
  exact Int.sub_self sHH

theorem cholResid_anti_wSq {sHH w1 w2 : Int} (hw : w1 <= w2) : cholResid sHH w2 <= cholResid sHH w1 := by
  unfold cholResid
  exact Int.sub_le_sub_left hw sHH

theorem cholResid_scale (k sHH wSq : Int) : cholResid (k * sHH) (k * wSq) = k * cholResid sHH wSq := by
  unfold cholResid
  exact (Int.mul_sub k sHH wSq).symm

theorem optGap_sample : optGap 15 10 = 5 := rfl

theorem rankTilde_sample : rankTilde 15 14 = 1 := rfl

theorem cholResid_sample : cholResid 10 5 = 5 := rfl

theorem cholResid_zero_sample : cholResid 7 0 = 7 := rfl

end AhdHeuristicErrorSplit
