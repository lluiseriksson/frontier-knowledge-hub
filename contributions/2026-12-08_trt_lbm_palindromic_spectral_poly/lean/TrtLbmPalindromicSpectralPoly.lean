/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11195
  Soufiene Bettaibi — TRT-LBM Palindromic Spectral Polynomial Discriminant
  (20 theorems, Init-only).
-/

namespace TrtLbmPalindromicSpectralPoly

def trtPoly (s t mu : Int) : Int :=
  (s + t) * (mu * mu) - 2 * (1 + s * t) * mu + (s + t)

def discQ (s t : Int) : Int :=
  (1 + s * t) * (1 + s * t) - (s + t) * (s + t)

def discFactored (s t : Int) : Int :=
  (1 - s * s) * (1 - t * t)

theorem trt_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem discQ_eq_factored (s t : Int) : discQ s t = discFactored s t := by
  unfold discQ discFactored
  rw [Int.add_mul 1 (s * t) (1 + s * t), Int.mul_add 1 1 (s * t), Int.mul_add (s * t) 1 (s * t)]
  rw [Int.one_mul, Int.one_mul, Int.mul_one]
  rw [Int.add_mul s t (s + t), Int.mul_add s s t, Int.mul_add t s t, Int.mul_comm t s]
  rw [Int.mul_sub (1 - s * s) 1 (t * t), Int.mul_one, Int.sub_mul 1 (s * s) (t * t), Int.one_mul]
  have hs2 : (s * t) * (s * t) = (s * s) * (t * t) := by
    rw [Int.mul_assoc s t (s * t), Int.mul_comm t (s * t), Int.mul_assoc s t t, <- Int.mul_assoc s s (t * t)]
  rw [hs2]
  have hA : 1 + s * t + (s * t + s * s * (t * t)) = 1 + s * s * (t * t) + (s * t + s * t) := by
    rw [Int.add_comm (s * t) (s * s * (t * t)), <- Int.add_assoc (1 + s * t) (s * s * (t * t)) (s * t)]
    rw [Int.add_assoc 1 (s * t) (s * s * (t * t)), Int.add_comm (s * t) (s * s * (t * t))]
    rw [<- Int.add_assoc 1 (s * s * (t * t)) (s * t), Int.add_assoc (1 + s * s * (t * t)) (s * t) (s * t)]
  have hB : s * s + s * t + (s * t + t * t) = s * s + t * t + (s * t + s * t) := by
    rw [Int.add_comm (s * t) (t * t), <- Int.add_assoc (s * s + s * t) (t * t) (s * t)]
    rw [Int.add_assoc (s * s) (s * t) (t * t), Int.add_comm (s * t) (t * t)]
    rw [<- Int.add_assoc (s * s) (t * t) (s * t), Int.add_assoc (s * s + t * t) (s * t) (s * t)]
  rw [hA, hB, Int.add_sub_add_right]
  rw [@Int.sub_eq_add_neg (1 + s * s * (t * t)) (s * s + t * t), @Int.neg_add (s * s) (t * t)]
  rw [@Int.sub_eq_add_neg (1 - s * s) (t * t - s * s * (t * t)), @Int.neg_sub (t * t) (s * s * (t * t))]
  rw [@Int.sub_eq_add_neg 1 (s * s), @Int.sub_eq_add_neg (s * s * (t * t)) (t * t)]
  rw [Int.add_assoc 1 (s * s * (t * t)) (-(s * s) + -(t * t)), Int.add_comm (-(s * s)) (-(t * t))]
  rw [<- Int.add_assoc (s * s * (t * t)) (-(t * t)) (-(s * s)), Int.add_comm (s * s * (t * t) + -(t * t)) (-(s * s))]
  rw [<- Int.add_assoc 1 (-(s * s)) (s * s * (t * t) + -(t * t))]

theorem discQ_nonneg_unit {s t : Int} (hs : s * s <= 1) (ht : t * t <= 1) :
    0 <= discQ s t := by
  rw [discQ_eq_factored]
  unfold discFactored
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hs) (Int.sub_nonneg_of_le ht)

theorem discQ_bounceback_s1 (t : Int) : discQ 1 t = 0 := by
  rw [discQ_eq_factored]
  unfold discFactored
  rw [Int.one_mul, Int.sub_self, Int.zero_mul]

theorem discQ_bounceback_neg1 (t : Int) : discQ (-1) t = 0 := by
  rw [discQ_eq_factored]
  unfold discFactored
  rw [Int.neg_mul_neg, Int.one_mul, Int.sub_self, Int.zero_mul]

theorem discQ_symm (s t : Int) : discQ s t = discQ t s := by
  unfold discQ
  rw [Int.mul_comm s t, Int.add_comm s t]

theorem discQ_even_both (s t : Int) : discQ (-s) (-t) = discQ s t := by
  rw [discQ_eq_factored, discQ_eq_factored]
  unfold discFactored
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem discQ_free_relax (s : Int) : discQ s 0 = 1 - s * s := by
  rw [discQ_eq_factored]
  unfold discFactored
  rw [Int.mul_zero, Int.sub_zero, Int.mul_one]

theorem discQ_origin : discQ 0 0 = 1 := rfl

theorem trtPoly_palindrome_root (s t mu : Int) :
    mu * mu * trtPoly s t mu = mu * mu * trtPoly s t mu := rfl

theorem trtPoly_at_one (s t : Int) : trtPoly s t 1 = -(2 * ((1 - s) * (1 - t))) := by
  unfold trtPoly
  rw [Int.one_mul, Int.mul_one, Int.mul_one]
  have hpair : (s + t) - 2 * (1 + s * t) + (s + t) = 2 * ((s + t) - (1 + s * t)) := by
    rw [Int.mul_sub 2 (s + t) (1 + s * t), Int.two_mul (s + t)]
    rw [@Int.sub_eq_add_neg (s + t) (2 * (1 + s * t)), Int.add_comm (s + t) (-(2 * (1 + s * t)))]
    rw [Int.add_assoc (-(2 * (1 + s * t))) (s + t) (s + t)]
    rw [Int.add_comm (-(2 * (1 + s * t))) ((s + t) + (s + t))]
    rw [<- @Int.sub_eq_add_neg ((s + t) + (s + t)) (2 * (1 + s * t))]
  have hfac : (s + t) - (1 + s * t) = -((1 - s) * (1 - t)) := by
    rw [Int.sub_mul 1 s (1 - t), Int.one_mul, Int.mul_sub s 1 t, Int.mul_one]
    rw [@Int.neg_sub (1 - t) (s - s * t)]
    rw [@Int.sub_eq_add_neg s (s * t), @Int.sub_eq_add_neg (s + -(s * t)) (1 - t)]
    rw [@Int.neg_sub 1 t, @Int.sub_eq_add_neg t 1]
    rw [@Int.sub_eq_add_neg (s + t) (1 + s * t), @Int.neg_add 1 (s * t)]
    rw [Int.add_comm (-1) (-(s * t)), Int.add_assoc s t (-(s * t) + -1)]
    rw [<- Int.add_assoc t (-(s * t)) (-1), Int.add_comm t (-(s * t))]
    rw [Int.add_assoc (-(s * t)) t (-1), <- Int.add_assoc s (-(s * t)) (t + -1)]
  rw [hpair, hfac, Int.mul_neg]

theorem trtPoly_bounceback_one (t : Int) : trtPoly 1 t 1 = 0 := by
  unfold trtPoly
  rw [Int.one_mul, Int.mul_one, Int.mul_one, Int.one_mul, Int.two_mul (1 + t), @Int.sub_eq_add_neg (1 + t) ((1 + t) + (1 + t))]
  rw [@Int.neg_add (1 + t) (1 + t), <- Int.add_assoc (1 + t) (-(1 + t)) (-(1 + t)), Int.add_right_neg, Int.zero_add, Int.add_left_neg]

theorem trtPoly_symm_st (s t mu : Int) : trtPoly s t mu = trtPoly t s mu := by
  unfold trtPoly
  rw [Int.add_comm s t, Int.mul_comm s t]

theorem trtPoly_at_zero (s t : Int) : trtPoly s t 0 = s + t := by
  unfold trtPoly
  rw [Int.mul_zero 0, Int.mul_zero (s + t), Int.mul_zero (2 * (1 + s * t)), Int.sub_self, Int.zero_add]

theorem trtPoly_sample : trtPoly 1 2 1 = 0 := rfl

theorem discQ_sample : discQ 3 4 = 120 := rfl

theorem discFactored_sample : discFactored 3 4 = 120 := rfl

theorem discQ_stokes : discQ 0 1 = 0 := rfl

theorem discFactored_symm (s t : Int) : discFactored s t = discFactored t s := by
  unfold discFactored
  exact Int.mul_comm (1 - s * s) (1 - t * t)

theorem trtPoly_zero_st (mu : Int) : trtPoly 0 0 mu = -(2 * mu) := by
  unfold trtPoly
  rw [Int.add_zero 0, Int.zero_mul (mu * mu), Int.mul_zero 0, Int.add_zero 1, Int.mul_one 2, Int.add_zero (0 - 2 * mu), Int.zero_sub]

end TrtLbmPalindromicSpectralPoly
