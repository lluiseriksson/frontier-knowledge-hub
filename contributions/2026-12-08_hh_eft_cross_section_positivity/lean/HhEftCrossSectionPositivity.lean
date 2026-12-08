/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11206
  Bär, Chargeishvili & Heinrich — Di-Higgs EFT Cross Section Positivity & Chi2
  (20 theorems, Init-only).
-/

namespace HhEftCrossSectionPositivity

def sigma2c (a1 a6 a2 u v : Int) : Int :=
  a1 * (u * u) + a6 * (u * v) + a2 * (v * v)

def discHeft (a1 a6 a2 : Int) : Int := 4 * (a1 * a2) - a6 * a6

def chi2Bin (sObs sFit : Int) : Int := (sObs - sFit) * (sObs - sFit)

theorem hh_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem sigma2c_complete_square (a1 a6 a2 u v : Int) :
    4 * a1 * sigma2c a1 a6 a2 u v =
    (2 * (a1 * u) + a6 * v) * (2 * (a1 * u) + a6 * v) + discHeft a1 a6 a2 * (v * v) := by
  unfold sigma2c discHeft
  rw [Int.mul_add (4 * a1) (a1 * (u * u) + a6 * (u * v)) (a2 * (v * v))]
  rw [Int.mul_add (4 * a1) (a1 * (u * u)) (a6 * (u * v))]
  rw [Int.add_mul (2 * (a1 * u)) (a6 * v) (2 * (a1 * u) + a6 * v)]
  rw [Int.mul_add (2 * (a1 * u)) (2 * (a1 * u)) (a6 * v), Int.mul_add (a6 * v) (2 * (a1 * u)) (a6 * v)]
  rw [Int.sub_mul (4 * (a1 * a2)) (a6 * a6) (v * v)]
  have h1 : 4 * a1 * (a1 * (u * u)) = (2 * (a1 * u)) * (2 * (a1 * u)) := by
    have ha : (a1 * a1) * (u * u) = (a1 * u) * (a1 * u) := by
      rw [Int.mul_assoc a1 a1 (u * u), <- Int.mul_assoc a1 u u, Int.mul_comm (a1 * u) u, <- Int.mul_assoc a1 u (a1 * u)]
    rw [Int.mul_assoc 4 a1 (a1 * (u * u)), <- Int.mul_assoc a1 a1 (u * u), ha]
    rw [show (4 : Int) = 2 * 2 from rfl, Int.mul_assoc 2 2 ((a1 * u) * (a1 * u))]
    rw [<- Int.mul_assoc 2 (a1 * u) (a1 * u), Int.mul_comm 2 ((2 * (a1 * u)) * (a1 * u))]
    rw [Int.mul_assoc (2 * (a1 * u)) (a1 * u) 2, Int.mul_comm (a1 * u) 2]
  have h2 : 4 * a1 * (a6 * (u * v)) = (2 * (a1 * u)) * (a6 * v) + (a6 * v) * (2 * (a1 * u)) := by
    rw [Int.mul_comm (a6 * v) (2 * (a1 * u)), <- Int.two_mul ((2 * (a1 * u)) * (a6 * v))]
    rw [<- Int.mul_assoc 2 (2 * (a1 * u)) (a6 * v), <- Int.mul_assoc 2 2 (a1 * u), show (2 : Int) * 2 = 4 from rfl]
    rw [Int.mul_assoc 4 a1 (a6 * (u * v)), <- Int.mul_assoc a6 u v, Int.mul_comm a6 u, Int.mul_assoc u a6 v, <- Int.mul_assoc a1 u (a6 * v), <- Int.mul_assoc 4 (a1 * u) (a6 * v)]
  have h3 : (a6 * v) * (a6 * v) = (a6 * a6) * (v * v) := by
    rw [Int.mul_assoc a6 v (a6 * v), Int.mul_comm v (a6 * v), Int.mul_assoc a6 v v, <- Int.mul_assoc a6 a6 (v * v)]
  have h4 : 4 * a1 * (a2 * (v * v)) = 4 * (a1 * a2) * (v * v) := by
    rw [Int.mul_assoc 4 a1 (a2 * (v * v)), <- Int.mul_assoc a1 a2 (v * v), <- Int.mul_assoc 4 (a1 * a2) (v * v)]
  rw [h1, h2, h3, h4]
  rw [@Int.sub_eq_add_neg (4 * (a1 * a2) * (v * v)) (a6 * a6 * (v * v))]
  rw [<- Int.add_assoc ((2 * (a1 * u)) * (2 * (a1 * u)) + (2 * (a1 * u)) * (a6 * v)) ((a6 * v) * (2 * (a1 * u))) (a6 * a6 * (v * v))]
  rw [Int.add_assoc ((2 * (a1 * u)) * (2 * (a1 * u)) + (2 * (a1 * u)) * (a6 * v) + (a6 * v) * (2 * (a1 * u))) (a6 * a6 * (v * v)) (4 * (a1 * a2) * (v * v) + -(a6 * a6 * (v * v)))]
  rw [Int.add_comm (4 * (a1 * a2) * (v * v)) (-(a6 * a6 * (v * v)))]
  rw [<- Int.add_assoc (a6 * a6 * (v * v)) (-(a6 * a6 * (v * v))) (4 * (a1 * a2) * (v * v)), Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc ((2 * (a1 * u)) * (2 * (a1 * u))) ((2 * (a1 * u)) * (a6 * v)) ((a6 * v) * (2 * (a1 * u)))]

theorem sigma2c_scaled_nonneg {a1 a6 a2 : Int} (hd : 0 <= discHeft a1 a6 a2) (u v : Int) :
    0 <= 4 * a1 * sigma2c a1 a6 a2 u v := by
  rw [sigma2c_complete_square]
  exact Int.add_nonneg (hh_sq_nonneg (2 * (a1 * u) + a6 * v)) (Int.mul_nonneg hd (hh_sq_nonneg v))

theorem discHeft_nonneg {a1 a6 a2 : Int} (h : a6 * a6 <= 4 * (a1 * a2)) :
    0 <= discHeft a1 a6 a2 :=
  Int.sub_nonneg_of_le h

theorem discHeft_even_a6 (a1 a6 a2 : Int) : discHeft a1 (-a6) a2 = discHeft a1 a6 a2 := by
  unfold discHeft
  rw [Int.neg_mul_neg]

theorem discHeft_symm (a1 a6 a2 : Int) : discHeft a1 a6 a2 = discHeft a2 a6 a1 := by
  unfold discHeft
  rw [Int.mul_comm a1 a2]

theorem discHeft_unmixed (a1 a2 : Int) : discHeft a1 0 a2 = 4 * (a1 * a2) := by
  unfold discHeft
  rw [Int.mul_zero, Int.sub_zero]

theorem sigma2c_sm_limit (a1 a6 a2 u : Int) : sigma2c a1 a6 a2 u 0 = a1 * (u * u) := by
  unfold sigma2c
  rw [Int.mul_zero u, Int.mul_zero 0, Int.mul_zero a6, Int.mul_zero a2, Int.add_zero, Int.add_zero]

theorem sigma2c_even (a1 a6 a2 u v : Int) : sigma2c a1 a6 a2 (-u) (-v) = sigma2c a1 a6 a2 u v := by
  unfold sigma2c
  rw [Int.neg_mul_neg u u, Int.neg_mul_neg u v, Int.neg_mul_neg v v]

theorem sigma2c_zero_mix {a1 a2 : Int} (h1 : 0 <= a1) (h2 : 0 <= a2) (u v : Int) :
    0 <= sigma2c a1 0 a2 u v := by
  unfold sigma2c
  rw [Int.zero_mul, Int.add_zero]
  exact Int.add_nonneg (Int.mul_nonneg h1 (hh_sq_nonneg u)) (Int.mul_nonneg h2 (hh_sq_nonneg v))

theorem sigma2c_zero_field (a1 a6 a2 : Int) : sigma2c a1 a6 a2 0 0 = 0 := by
  unfold sigma2c
  rw [Int.mul_zero 0, Int.mul_zero a1, Int.mul_zero a6, Int.mul_zero a2, Int.add_zero, Int.add_zero]

theorem sigma2c_degenerate_root : sigma2c 4 (-4) 1 1 2 = 0 := rfl

theorem chi2Bin_nonneg (sObs sFit : Int) : 0 <= chi2Bin sObs sFit :=
  hh_sq_nonneg (sObs - sFit)

theorem chi2Bin_exact_fit (s : Int) : chi2Bin s s = 0 := by
  unfold chi2Bin
  rw [Int.sub_self, Int.mul_zero]

theorem chi2Bin_symm (sObs sFit : Int) : chi2Bin sObs sFit = chi2Bin sFit sObs := by
  unfold chi2Bin
  rw [<- Int.neg_sub sObs sFit, Int.neg_mul_neg]

theorem chi2Bin_shift (sObs sFit c : Int) : chi2Bin (sObs + c) (sFit + c) = chi2Bin sObs sFit := by
  unfold chi2Bin
  rw [Int.add_sub_add_right]

theorem chi2Bin_scale (k sObs sFit : Int) :
    chi2Bin (k * sObs) (k * sFit) = k * k * chi2Bin sObs sFit := by
  unfold chi2Bin
  rw [<- Int.mul_sub k sObs sFit]
  rw [Int.mul_assoc k (sObs - sFit) (k * (sObs - sFit)), Int.mul_comm (sObs - sFit) (k * (sObs - sFit))]
  rw [Int.mul_assoc k (sObs - sFit) (sObs - sFit), <- Int.mul_assoc k k ((sObs - sFit) * (sObs - sFit))]

theorem discHeft_sample : discHeft 62 (-24) 10 = 1904 := rfl

theorem sigma2c_sample : sigma2c 62 (-24) 10 1 0 = 62 := rfl

theorem chi2Bin_sample : chi2Bin 62 58 = 16 := rfl

end HhEftCrossSectionPositivity
