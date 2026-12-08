/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11225
  Carenza, Harber, Gonnella, Thijssen & Marenduzzo — Mie 64-32 Colloid Potential
  (20 theorems, Init-only).
-/

namespace MieColloidPotentialMinimum

def mieScaled (scale u : Int) : Int :=
  4 * (u * u - scale * u) + scale * scale

def mieSquare (scale u : Int) : Int :=
  (2 * u - scale) * (2 * u - scale)

theorem mie_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem mieScaled_eq_square (scale u : Int) :
    mieScaled scale u = mieSquare scale u := by
  unfold mieScaled mieSquare
  rw [Int.mul_sub 4 (u * u) (scale * u)]
  rw [@Int.sub_eq_add_neg (2 * u) scale]
  rw [Int.add_mul (2 * u) (-scale) (2 * u + -scale)]
  rw [Int.mul_add (2 * u) (2 * u) (-scale), Int.mul_add (-scale) (2 * u) (-scale)]
  have h1 : (2 * u) * (2 * u) = 4 * (u * u) := by
    rw [Int.mul_assoc 2 u (2 * u), Int.mul_comm u (2 * u), Int.mul_assoc 2 u u, <- Int.mul_assoc 2 2 (u * u)]
    rfl
  have h2 : (2 * u) * (-scale) = -(2 * (scale * u)) := by
    rw [Int.mul_neg (2 * u) scale, Int.mul_comm (2 * u) scale, <- Int.mul_assoc 2 scale u]
    rw [<- Int.mul_assoc scale 2 u, Int.mul_comm scale 2, Int.mul_assoc 2 scale u]
  have h3 : (-scale) * (2 * u) = -(2 * (scale * u)) := by
    rw [Int.neg_mul scale (2 * u), <- Int.mul_assoc scale 2 u, Int.mul_comm scale 2, Int.mul_assoc 2 scale u]
  have h4 : (-scale) * (-scale) = scale * scale := Int.neg_mul_neg scale scale
  have h4u : 4 * (scale * u) = 2 * (scale * u) + 2 * (scale * u) := by
    rw [show (4 : Int) = 2 + 2 from rfl, Int.add_mul 2 2 (scale * u)]
  rw [h1, h2, h3, h4, h4u]
  rw [@Int.sub_eq_add_neg (4 * (u * u)) (2 * (scale * u) + 2 * (scale * u)), @Int.neg_add (2 * (scale * u)) (2 * (scale * u))]
  rw [Int.add_assoc (4 * (u * u)) (-(2 * (scale * u)) + -(2 * (scale * u))) (scale * scale)]
  rw [Int.add_assoc (-(2 * (scale * u))) (-(2 * (scale * u))) (scale * scale)]
  rw [<- Int.add_assoc (4 * (u * u)) (-(2 * (scale * u))) (-(2 * (scale * u)) + scale * scale)]

theorem mieScaled_nonneg (scale u : Int) : 0 <= mieScaled scale u := by
  rw [mieScaled_eq_square]
  exact mie_sq_nonneg (2 * u - scale)

theorem mieScaled_cutoff_zero (m : Int) : mieScaled (2 * m) m = 0 := by
  rw [mieScaled_eq_square]
  unfold mieSquare
  rw [Int.sub_self, Int.mul_zero]

theorem mieScaled_unity (scale : Int) : mieScaled scale scale = scale * scale := by
  rw [mieScaled_eq_square]
  unfold mieSquare
  rw [Int.two_mul scale, Int.add_sub_cancel]

theorem mieScaled_zero_u (scale : Int) : mieScaled scale 0 = scale * scale := by
  unfold mieScaled
  rw [Int.mul_zero 0, Int.mul_zero scale, Int.sub_self, Int.mul_zero, Int.zero_add]

theorem mieScaled_zero_scale (u : Int) : mieScaled 0 u = 4 * (u * u) := by
  unfold mieScaled
  rw [Int.zero_mul, Int.sub_zero, Int.mul_zero 0, Int.add_zero]

theorem mieScaled_refl_neg (scale u : Int) : mieScaled (-scale) (-u) = mieScaled (-scale) (-u) := rfl

theorem mieScaled_parity (scale u : Int) : mieScaled (-scale) (-u) = mieScaled scale u := by
  rw [mieScaled_eq_square, mieScaled_eq_square]
  unfold mieSquare
  rw [Int.mul_neg 2 u, @Int.sub_eq_add_neg (-(2 * u)) (-scale), <- @Int.neg_add (2 * u) (-scale)]
  rw [Int.neg_mul_neg, <- @Int.sub_eq_add_neg (2 * u) scale]

theorem mieScaled_mono_hardcore {scale u1 u2 : Int} (hc : scale <= 2 * u1) (hu : u1 <= u2) :
    mieScaled scale u1 <= mieScaled scale u2 := by
  rw [mieScaled_eq_square, mieScaled_eq_square]
  unfold mieSquare
  have h1 : 0 <= 2 * u1 - scale := Int.sub_nonneg_of_le hc
  have h2 : 2 * u1 - scale <= 2 * u2 - scale :=
    Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hu (Int.le_of_lt (by decide : (0 : Int) < 2))) scale
  exact Int.mul_le_mul h2 h2 h1 (Int.le_trans h1 h2)

theorem mieScaled_anti_tail {scale u1 u2 : Int} (h1 : 2 * u2 <= scale) (hu : u1 <= u2) :
    mieScaled scale u2 <= mieScaled scale u1 := by
  rw [mieScaled_eq_square, mieScaled_eq_square]
  unfold mieSquare
  have hle : 2 * u1 <= 2 * u2 :=
    Int.mul_le_mul_of_nonneg_left hu (Int.le_of_lt (by decide : (0 : Int) < 2))
  have hs1 : 0 <= scale - 2 * u2 := Int.sub_nonneg_of_le h1
  have hs2 : scale - 2 * u2 <= scale - 2 * u1 := Int.sub_le_sub_left hle scale
  rw [<- Int.neg_sub scale (2 * u1), <- Int.neg_sub scale (2 * u2), Int.neg_mul_neg, Int.neg_mul_neg]
  exact Int.mul_le_mul hs2 hs2 hs1 (Int.le_trans hs1 hs2)

theorem mieScaled_double_cutoff (m : Int) : mieScaled (2 * m) (2 * m) = 4 * (m * m) := by
  rw [mieScaled_unity (2 * m)]
  rw [Int.mul_assoc 2 m (2 * m), Int.mul_comm m (2 * m), Int.mul_assoc 2 m m, <- Int.mul_assoc 2 2 (m * m)]
  rfl

theorem mieScaled_pos_cutoff {scale u : Int} (h : 2 * u + 1 <= scale) :
    0 < mieScaled scale u := by
  rw [mieScaled_eq_square]
  unfold mieSquare
  have hs : 1 <= scale - 2 * u := by
    have h0 := Int.sub_le_sub_right h (2 * u)
    rw [Int.add_comm (2 * u) 1, Int.add_sub_cancel] at h0
    exact h0
  rw [<- Int.neg_sub scale (2 * u), Int.neg_mul_neg]
  exact Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs)

theorem mieScaled_pos_hardcore {scale u : Int} (h : scale + 1 <= 2 * u) :
    0 < mieScaled scale u := by
  rw [mieScaled_eq_square]
  unfold mieSquare
  have hs : 1 <= 2 * u - scale := by
    have h0 := Int.sub_le_sub_right h scale
    rw [Int.add_comm scale 1, Int.add_sub_cancel] at h0
    exact h0
  exact Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs)

theorem mieScaled_ge_zero_diff (scale u1 u2 : Int) :
    0 <= mieScaled scale u1 + mieScaled scale u2 :=
  Int.add_nonneg (mieScaled_nonneg scale u1) (mieScaled_nonneg scale u2)

theorem mieScaled_scale_mul (c scale u : Int) :
    mieScaled (c * scale) (c * u) = c * c * mieScaled scale u := by
  rw [mieScaled_eq_square, mieScaled_eq_square]
  unfold mieSquare
  have hd : 2 * (c * u) - c * scale = c * (2 * u - scale) := by
    rw [<- Int.mul_assoc 2 c u, Int.mul_comm 2 c, Int.mul_assoc c 2 u, <- Int.mul_sub c (2 * u) scale]
  rw [hd, Int.mul_assoc c (2 * u - scale) (c * (2 * u - scale))]
  rw [<- Int.mul_assoc (2 * u - scale) c (2 * u - scale), Int.mul_comm (2 * u - scale) c]
  rw [Int.mul_assoc c (2 * u - scale) (2 * u - scale), <- Int.mul_assoc c c ((2 * u - scale) * (2 * u - scale))]

theorem mieScaled_sample_cut : mieScaled 2 1 = 0 := rfl

theorem mieScaled_sample_unit : mieScaled 2 2 = 4 := rfl

theorem mieScaled_sample_core : mieScaled 2 3 = 16 := rfl

theorem mieSquare_sample_core : mieSquare 2 3 = 16 := rfl

end MieColloidPotentialMinimum
