/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11193
  Tanaka, Yoshino, Yatabe & Nakamura — Codec PGD Box Clamping & STFT Error Bounds
  (20 theorems, Init-only).
-/

namespace AudioCodecCosineProjectionBound

def boxClamp (x eps : Int) : Int :=
  if x <= -eps then -eps else if eps <= x then eps else x

def stftDiffSq (a b : Int) : Int := (a - b) * (a - b)

theorem aud_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem boxClamp_lower {x eps : Int} (h : 0 <= eps) : -eps <= boxClamp x eps := by
  unfold boxClamp
  have hneg : -eps <= eps := Int.le_trans (Int.neg_nonpos_of_nonneg h) h
  split
  · exact Int.le_refl (-eps)
  · split
    · exact hneg
    · next hn _ => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem boxClamp_upper {x eps : Int} (h : 0 <= eps) : boxClamp x eps <= eps := by
  unfold boxClamp
  have hneg : -eps <= eps := Int.le_trans (Int.neg_nonpos_of_nonneg h) h
  split
  · exact hneg
  · split
    · exact Int.le_refl eps
    · next _ hn2 => exact Int.le_of_lt (Int.lt_of_not_ge hn2)

theorem boxClamp_fixed {x eps : Int} (hl : -eps <= x) (hu : x <= eps) : boxClamp x eps = x := by
  unfold boxClamp
  split
  · next h1 => exact Int.le_antisymm hl h1
  · split
    · next h2 => exact Int.le_antisymm h2 hu
    · rfl

theorem boxClamp_zero_center {eps : Int} (h : 0 <= eps) : boxClamp 0 eps = 0 :=
  boxClamp_fixed (Int.neg_nonpos_of_nonneg h) h

theorem boxClamp_zero_budget (x : Int) : boxClamp x 0 = 0 := by
  unfold boxClamp
  rw [Int.neg_zero]
  split
  · rfl
  · split
    · rfl
    · next hn1 hn2 =>
      have hgt : (0 : Int) < x := Int.lt_of_not_ge hn1
      exact absurd (Int.le_of_lt hgt) hn2

theorem boxClamp_upper_sat {x eps : Int} (h : 0 <= eps) (hx : eps <= x) : boxClamp x eps = eps := by
  unfold boxClamp
  match Int.decLe x (-eps) with
  | isTrue h1 =>
    rw [ite_eq_left h1]
    exact Int.le_antisymm (Int.le_trans (Int.neg_nonpos_of_nonneg h) h) (Int.le_trans hx h1)
  | isFalse h1 =>
    rw [ite_eq_right h1, ite_eq_left hx]

theorem boxClamp_lower_sat {x eps : Int} (hx : x <= -eps) : boxClamp x eps = -eps := by
  unfold boxClamp
  split
  · rfl
  · next hn => exact absurd hx hn

theorem boxClamp_mono_x {x1 x2 eps : Int} (h : 0 <= eps) (hx : x1 <= x2) :
    boxClamp x1 eps <= boxClamp x2 eps := by
  unfold boxClamp
  have hneg : -eps <= eps := Int.le_trans (Int.neg_nonpos_of_nonneg h) h
  match Int.decLe x1 (-eps), Int.decLe x2 (-eps) with
  | isTrue h1, isTrue h2 =>
    rw [ite_eq_left h1, ite_eq_left h2]
    exact Int.le_refl (-eps)
  | isTrue h1, isFalse h2 =>
    rw [ite_eq_left h1, ite_eq_right h2]
    match Int.decLe eps x2 with
    | isTrue u2 => rw [ite_eq_left u2]; exact hneg
    | isFalse u2 => rw [ite_eq_right u2]; exact Int.le_of_lt (Int.lt_of_not_ge h2)
  | isFalse h1, isTrue h2 =>
    exact absurd (Int.le_trans hx h2) h1
  | isFalse h1, isFalse h2 =>
    rw [ite_eq_right h1, ite_eq_right h2]
    match Int.decLe eps x1, Int.decLe eps x2 with
    | isTrue u1, isTrue u2 => rw [ite_eq_left u1, ite_eq_left u2]; exact Int.le_refl eps
    | isTrue u1, isFalse u2 => exact absurd (Int.le_trans u1 hx) u2
    | isFalse u1, isTrue u2 =>
      rw [ite_eq_right u1, ite_eq_left u2]
      exact Int.le_of_lt (Int.lt_of_not_ge u1)
    | isFalse u1, isFalse u2 =>
      rw [ite_eq_right u1, ite_eq_right u2]
      exact hx

theorem boxClamp_odd {x eps : Int} (h : 0 <= eps) : boxClamp (-x) eps = -(boxClamp x eps) := by
  unfold boxClamp
  match Int.decLe (-x) (-eps) with
  | isTrue h1 =>
    have hx : eps <= x := by
      have hn := Int.neg_le_neg h1
      rw [Int.neg_neg, Int.neg_neg] at hn
      exact hn
    rw [ite_eq_left h1]
    match Int.decLe x (-eps) with
    | isTrue h2 =>
      rw [ite_eq_left h2]
      have heq : -eps = eps :=
        Int.le_antisymm (Int.le_trans (Int.neg_nonpos_of_nonneg h) h) (Int.le_trans hx h2)
      rw [Int.neg_neg, heq]
    | isFalse h2 =>
      rw [ite_eq_right h2, ite_eq_left hx]
  | isFalse h1 =>
    rw [ite_eq_right h1]
    match Int.decLe eps (-x) with
    | isTrue h2 =>
      have hx : x <= -eps := by
        have hn := Int.neg_le_neg h2
        rw [Int.neg_neg] at hn
        exact hn
      rw [ite_eq_left h2, ite_eq_left hx, Int.neg_neg]
    | isFalse h2 =>
      rw [ite_eq_right h2]
      match Int.decLe x (-eps) with
      | isTrue h3 =>
        have hn := Int.neg_le_neg h3
        rw [Int.neg_neg] at hn
        exact absurd hn h2
      | isFalse h3 =>
        match Int.decLe eps x with
        | isTrue h4 => exact absurd (Int.neg_le_neg h4) h1
        | isFalse h4 => rw [ite_eq_right h3, ite_eq_right h4]

theorem stftDiffSq_nonneg (a b : Int) : 0 <= stftDiffSq a b :=
  aud_sq_nonneg (a - b)

theorem stftDiffSq_exact (a : Int) : stftDiffSq a a = 0 := by
  unfold stftDiffSq
  rw [Int.sub_self, Int.mul_zero]

theorem stftDiffSq_symm (a b : Int) : stftDiffSq a b = stftDiffSq b a := by
  unfold stftDiffSq
  rw [<- Int.neg_sub b a, Int.neg_mul_neg]

theorem stftDiffSq_shift (a b c : Int) : stftDiffSq (a + c) (b + c) = stftDiffSq a b := by
  unfold stftDiffSq
  rw [Int.add_sub_add_right]

theorem stftDiffSq_neg (a b : Int) : stftDiffSq (-a) (-b) = stftDiffSq a b := by
  unfold stftDiffSq
  rw [@Int.sub_eq_add_neg (-a) (-b), <- @Int.neg_add a (-b), Int.neg_mul_neg, <- @Int.sub_eq_add_neg a b]

theorem stftDiffSq_scale (k a b : Int) : stftDiffSq (k * a) (k * b) = k * k * stftDiffSq a b := by
  unfold stftDiffSq
  rw [<- Int.mul_sub k a b]
  rw [Int.mul_assoc k (a - b) (k * (a - b)), Int.mul_comm (a - b) (k * (a - b))]
  rw [Int.mul_assoc k (a - b) (a - b), <- Int.mul_assoc k k ((a - b) * (a - b))]

theorem boxClamp_sample_hi : boxClamp 10 3 = 3 := rfl

theorem boxClamp_sample_lo : boxClamp (-10) 3 = -3 := rfl

theorem boxClamp_sample_mid : boxClamp 2 3 = 2 := rfl

theorem stftDiffSq_sample : stftDiffSq 5 2 = 9 := rfl

end AudioCodecCosineProjectionBound
