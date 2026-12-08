namespace FiniteDifferencesPolynomialTranslation

def fwdDiff (f : Nat → Int) (k : Nat) : Int := f (k + 1) - f k

def fwdDiff2 (f : Nat → Int) (k : Nat) : Int := fwdDiff (fwdDiff f) k

def binomCoeffProd (n k : Nat) : Nat := (n - k) + k

def sharpAdjDen (k : Nat) : Nat := k + 1

def translationPolyTerm (a s p : Int) : Int := a * s * p

theorem binom_shift_sum (n k : Nat) (h : k ≤ n) :
    binomCoeffProd n k = n := by
  unfold binomCoeffProd
  exact Nat.sub_add_cancel h

theorem alt_diff_1_sign (u0 u1 : Int) :
    -(u1 - u0) = u0 - u1 := by
  rw [@Int.sub_eq_add_neg u1 u0, @Int.neg_add u1 (-u0), Int.neg_neg u0]
  rw [Int.add_comm (-u1) u0, ← @Int.sub_eq_add_neg u0 u1]

theorem alt_diff_2_expand (f : Nat → Int) (k : Nat) :
    fwdDiff2 f k = (f (k + 2) - f (k + 1)) - (f (k + 1) - f k) := by
  unfold fwdDiff2 fwdDiff
  rfl

theorem fwd_diff_nonneg_of_le (u0 u1 : Int) (h : u0 ≤ u1) :
    0 ≤ u1 - u0 := Int.sub_nonneg.mpr h

theorem alt_diff_1_nonneg_of_dec (u0 u1 : Int) (h : u1 ≤ u0) :
    0 ≤ -(u1 - u0) := by
  rw [alt_diff_1_sign u0 u1]
  exact Int.sub_nonneg.mpr h

theorem bernstein_weight_nonneg (a s c : Int) (ha : 0 ≤ a) (hs : 0 ≤ s) (hc : 0 ≤ c) :
    0 ≤ translationPolyTerm a s c := by
  unfold translationPolyTerm
  exact Int.mul_nonneg (Int.mul_nonneg ha hs) hc

theorem binomial_diff_n3_m0 : (2 + 1) ^ 3 - 0 = 27 := by decide

theorem binomial_diff_n3_m1 : (2 : Int) * (1 + 2) ^ 2 = 18 := by decide

theorem binomial_diff_n3_m2 : (2 : Int) ^ 2 * (1 + 2) = 12 := by decide

theorem binomial_diff_n3_m3 : (2 : Int) ^ 3 * 1 = 8 := by decide

theorem sharp_adj_threshold_pos (k : Nat) : 0 < sharpAdjDen k := by
  unfold sharpAdjDen
  exact Nat.succ_pos k

theorem sharp_adj_ratio_n4_k0 : 4 ≤ 4 * (0 + 1) := by decide

theorem sharp_adj_ratio_n4_k1 : 3 ≤ 2 * (1 + 1) := by decide

theorem sharp_adj_ratio_n4_k2 : 2 ≤ 1 * (2 + 1) := by decide

theorem pascal_reversal_index_sym (n k : Nat) (h : k ≤ n) :
    n - (n - k) = k := Nat.sub_sub_self h

theorem pascal_interval_len (n m k : Nat) (h : k + m ≤ n) :
    (n - k - m) + (k + m) = n := by
  rw [Nat.sub_sub n k m]
  exact Nat.sub_add_cancel h

theorem tn_minor_order_bound (p r m : Nat) (hpr : p ≤ r) (hrm : r ≤ m) :
    p ≤ m := Nat.le_trans hpr hrm

theorem tn_index_domination_shift (i s d : Nat) (h : i ≤ s) :
    i + d ≤ s + d := Nat.add_le_add_right h d

theorem reversal_alt_sign_2 (x : Int) : (-1 : Int) * ((-1 : Int) * x) = x := by
  rw [← Int.mul_assoc (-1) (-1) x]
  have hm : (-1 : Int) * (-1) = 1 := rfl
  rw [hm, Int.one_mul x]

theorem pascal_step_identity (a b : Nat) :
    (a + b) + (a + b) = 2 * (a + b) := (Nat.two_mul (a + b)).symm

end FiniteDifferencesPolynomialTranslation
