/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11139
  Zhang, Ma & Zhou — Doubly-Robust Propensity Score Weight Identity & Efficiency Bounds
  (20 theorems, Init-only).
-/

namespace QtePropensityScoreIdentity

def ipwNum (s a pi : Int) : Int := a * (s - pi) - (s - a) * pi

def residNum (s a pi : Int) : Int := s * (a - pi)

def piVarNum (s pi : Int) : Int := pi * (s - pi)

theorem qte_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem ipwNum_eq_residNum (s a pi : Int) : ipwNum s a pi = residNum s a pi := by
  unfold ipwNum residNum
  rw [Int.mul_sub a s pi, Int.sub_mul s a pi, Int.mul_sub s a pi]
  rw [Int.mul_comm a s, Int.mul_comm s pi]
  rw [@Int.sub_eq_add_neg (s * a - a * pi) (pi * s - a * pi), @Int.neg_sub (pi * s) (a * pi)]
  rw [@Int.sub_eq_add_neg (s * a) (a * pi), @Int.sub_eq_add_neg (a * pi) (pi * s)]
  rw [Int.add_comm (a * pi) (-(pi * s)), Int.add_assoc (s * a) (-(a * pi)) (-(pi * s) + a * pi)]
  rw [Int.add_comm (-(pi * s)) (a * pi), <- Int.add_assoc (-(a * pi)) (a * pi) (-(pi * s))]
  rw [Int.add_left_neg, Int.zero_add, <- @Int.sub_eq_add_neg (s * a) (pi * s)]

theorem ipwNum_treated (s pi : Int) : ipwNum s s pi = s * (s - pi) := by
  rw [ipwNum_eq_residNum]
  rfl

theorem ipwNum_control (s pi : Int) : ipwNum s 0 pi = -(s * pi) := by
  rw [ipwNum_eq_residNum]
  unfold residNum
  rw [Int.zero_sub, Int.mul_neg]

theorem ipwNum_bal (s a : Int) : ipwNum s a a = 0 := by
  rw [ipwNum_eq_residNum]
  unfold residNum
  rw [Int.sub_self, Int.mul_zero]

theorem ipwNum_complement (s a pi : Int) : ipwNum s (s - a) (s - pi) = -(ipwNum s a pi) := by
  rw [ipwNum_eq_residNum, ipwNum_eq_residNum]
  unfold residNum
  have hd : s - a - (s - pi) = -(a - pi) := by
    rw [@Int.sub_eq_add_neg (s - a) (s - pi), @Int.neg_sub s pi]
    rw [@Int.sub_eq_add_neg s a, @Int.sub_eq_add_neg pi s]
    rw [Int.add_comm pi (-s), Int.add_assoc s (-a) (-s + pi), Int.add_comm (-a) (-s + pi)]
    rw [<- Int.add_assoc s (-s + pi) (-a), <- Int.add_assoc s (-s) pi, Int.add_right_neg, Int.zero_add]
    rw [@Int.neg_sub a pi, <- @Int.sub_eq_add_neg pi a]
  rw [hd, Int.mul_neg]

theorem ipwNum_mono_a {s a1 a2 pi : Int} (hs : 0 <= s) (ha : a1 <= a2) :
    ipwNum s a1 pi <= ipwNum s a2 pi := by
  rw [ipwNum_eq_residNum, ipwNum_eq_residNum]
  unfold residNum
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right ha pi) hs

theorem ipwNum_anti_pi {s a p1 p2 : Int} (hs : 0 <= s) (hp : p1 <= p2) :
    ipwNum s a p2 <= ipwNum s a p1 := by
  rw [ipwNum_eq_residNum, ipwNum_eq_residNum]
  unfold residNum
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_left hp a) hs

theorem ipwNum_scale (k s a pi : Int) :
    ipwNum (k * s) (k * a) (k * pi) = k * k * ipwNum s a pi := by
  rw [ipwNum_eq_residNum, ipwNum_eq_residNum]
  unfold residNum
  rw [<- Int.mul_sub k a pi, Int.mul_assoc k s (k * (a - pi)), Int.mul_comm s (k * (a - pi))]
  rw [Int.mul_assoc k (a - pi) s, Int.mul_comm (a - pi) s, <- Int.mul_assoc k k (s * (a - pi))]

theorem piVarNum_nonneg {s pi : Int} (h0 : 0 <= pi) (hs : pi <= s) : 0 <= piVarNum s pi :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le hs)

theorem piVarNum_symm (s pi : Int) : piVarNum s (s - pi) = piVarNum s pi := by
  unfold piVarNum
  have h1 : s - (s - pi) = pi := by
    rw [@Int.sub_eq_add_neg s (s - pi), @Int.neg_sub s pi, @Int.sub_eq_add_neg pi s]
    rw [Int.add_comm pi (-s), <- Int.add_assoc s (-s) pi, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.mul_comm (s - pi) pi]

theorem piVarNum_zero (s : Int) : piVarNum s 0 = 0 := by
  unfold piVarNum
  exact Int.zero_mul (s - 0)

theorem piVarNum_full (s : Int) : piVarNum s s = 0 := by
  unfold piVarNum
  rw [Int.sub_self, Int.mul_zero]

theorem piVarNum_quad_max (s pi : Int) :
    4 * piVarNum s pi + (2 * pi - s) * (2 * pi - s) = s * s := by
  unfold piVarNum
  have hfac : 4 * (pi * (s - pi)) = 4 * (pi * s) - 4 * (pi * pi) := by
    rw [Int.mul_sub pi s pi, Int.mul_sub 4 (pi * s) (pi * pi)]
  rw [hfac]
  rw [Int.sub_mul (2 * pi) s (2 * pi - s), Int.mul_sub (2 * pi) (2 * pi) s, Int.mul_sub s (2 * pi) s]
  rw [Int.mul_comm s (2 * pi)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  have h22 : 2 * pi * (2 * pi) = 4 * (pi * pi) := by
    rw [Int.mul_assoc 2 pi (2 * pi), Int.mul_comm pi (2 * pi), Int.mul_assoc 2 pi pi, <- Int.mul_assoc 2 2 (pi * pi), h4]
  have h2ps : 2 * pi * s = 2 * (pi * s) := Int.mul_assoc 2 pi s
  have h24 : 2 * (pi * s) + 2 * (pi * s) = 4 * (pi * s) := by
    have ht : (2 : Int) + 2 = 4 := rfl
    rw [<- Int.add_mul 2 2 (pi * s), ht]
  rw [h22, h2ps]
  rw [@Int.sub_eq_add_neg (4 * (pi * s)) (4 * (pi * pi))]
  rw [@Int.sub_eq_add_neg (4 * (pi * pi)) (2 * (pi * s)), @Int.sub_eq_add_neg (2 * (pi * s)) (s * s)]
  rw [@Int.sub_eq_add_neg (4 * (pi * pi) + -(2 * (pi * s))) (2 * (pi * s) + -(s * s))]
  rw [@Int.neg_add (2 * (pi * s)) (-(s * s)), Int.neg_neg]
  rw [Int.add_assoc (4 * (pi * s)) (-(4 * (pi * pi))) ((4 * (pi * pi) + -(2 * (pi * s))) + (-(2 * (pi * s)) + s * s))]
  rw [Int.add_assoc (4 * (pi * pi)) (-(2 * (pi * s))) (-(2 * (pi * s)) + s * s)]
  rw [<- Int.add_assoc (-(4 * (pi * pi))) (4 * (pi * pi)) (-(2 * (pi * s)) + (-(2 * (pi * s)) + s * s))]
  rw [Int.add_left_neg, Int.zero_add]
  rw [<- Int.add_assoc (-(2 * (pi * s))) (-(2 * (pi * s))) (s * s)]
  rw [<- @Int.neg_add (2 * (pi * s)) (2 * (pi * s)), h24]
  rw [<- Int.add_assoc (4 * (pi * s)) (-(4 * (pi * s))) (s * s), Int.add_right_neg, Int.zero_add]

theorem piVarNum_le_quarter (s pi : Int) : 4 * piVarNum s pi <= s * s := by
  have h1 := Int.add_le_add_left (qte_sq_nonneg (2 * pi - s)) (4 * piVarNum s pi)
  rw [Int.add_zero] at h1
  rw [piVarNum_quad_max] at h1
  exact h1

theorem piVarNum_scale (k s pi : Int) : piVarNum (k * s) (k * pi) = k * k * piVarNum s pi := by
  unfold piVarNum
  rw [<- Int.mul_sub k s pi, Int.mul_assoc k pi (k * (s - pi)), Int.mul_comm pi (k * (s - pi))]
  rw [Int.mul_assoc k (s - pi) pi, Int.mul_comm (s - pi) pi, <- Int.mul_assoc k k (pi * (s - pi))]

theorem ipwNum_sample_treat : ipwNum 4 4 1 = 12 := rfl

theorem ipwNum_sample_ctrl : ipwNum 4 0 1 = -4 := by decide

theorem piVarNum_sample : piVarNum 4 1 = 3 := rfl

theorem piVarNum_half_sample : piVarNum 4 2 = 4 := rfl

end QtePropensityScoreIdentity
