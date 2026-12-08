/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11143
  Chen, He & Chen — Metric-Space Directional Dependence Indicator Variance & Normalized Score
  (20 theorems, Init-only).
-/

namespace MetricSpaceDependenceBounds

def indVarNum (n k : Int) : Int := n * k - k * k

def depNum (d nRes : Int) : Int := d - nRes

theorem ms_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem indVarNum_factored (n k : Int) : indVarNum n k = k * (n - k) := by
  unfold indVarNum
  rw [Int.mul_sub k n k, Int.mul_comm k n]

theorem indVarNum_nonneg {n k : Int} (hk : 0 <= k) (hkn : k <= n) : 0 <= indVarNum n k := by
  rw [indVarNum_factored]
  exact Int.mul_nonneg hk (Int.sub_nonneg_of_le hkn)

theorem indVarNum_zero (n : Int) : indVarNum n 0 = 0 := by
  rw [indVarNum_factored, Int.zero_mul]

theorem indVarNum_full (n : Int) : indVarNum n n = 0 := by
  rw [indVarNum_factored, Int.sub_self, Int.mul_zero]

theorem indVarNum_symm (n k : Int) : indVarNum n (n - k) = indVarNum n k := by
  rw [indVarNum_factored, indVarNum_factored]
  have h1 : n - (n - k) = k := by
    rw [@Int.sub_eq_add_neg n (n - k), @Int.neg_sub n k, @Int.sub_eq_add_neg k n]
    rw [Int.add_comm k (-n), <- Int.add_assoc n (-n) k, Int.add_right_neg, Int.zero_add]
  rw [h1, Int.mul_comm (n - k) k]

theorem indVarNum_quad_max (n k : Int) :
    4 * indVarNum n k + (2 * k - n) * (2 * k - n) = n * n := by
  rw [indVarNum_factored]
  rw [Int.sub_mul (2 * k) n (2 * k - n), Int.mul_sub (2 * k) (2 * k) n, Int.mul_sub n (2 * k) n]
  rw [Int.mul_comm n (2 * k)]
  have h4 : (2 : Int) * 2 = 4 := rfl
  have h22 : 2 * k * (2 * k) = 4 * (k * k) := by
    rw [Int.mul_assoc 2 k (2 * k), Int.mul_comm k (2 * k), Int.mul_assoc 2 k k, <- Int.mul_assoc 2 2 (k * k), h4]
  have h2kn : 2 * k * n = 2 * (k * n) := Int.mul_assoc 2 k n
  have h4s : 4 * (k * n - k * k) = 4 * (k * n) - 4 * (k * k) := Int.mul_sub 4 (k * n) (k * k)
  -- Expand directly from 4*(k*(n - k)):
  have hfac : 4 * (k * (n - k)) = 4 * (k * n) - 4 * (k * k) := by
    rw [Int.mul_sub k n k, Int.mul_sub 4 (k * n) (k * k)]
  rw [hfac, h22, h2kn]
  have h24 : 2 * (k * n) + 2 * (k * n) = 4 * (k * n) := by
    have ht : (2 : Int) + 2 = 4 := rfl
    rw [<- Int.add_mul 2 2 (k * n), ht]
  rw [@Int.sub_eq_add_neg (4 * (k * n)) (4 * (k * k))]
  rw [@Int.sub_eq_add_neg (4 * (k * k)) (2 * (k * n)), @Int.sub_eq_add_neg (2 * (k * n)) (n * n)]
  rw [@Int.sub_eq_add_neg (4 * (k * k) + -(2 * (k * n))) (2 * (k * n) + -(n * n))]
  rw [@Int.neg_add (2 * (k * n)) (-(n * n)), Int.neg_neg]
  -- Group (4*kn - 4*kk) + ((4*kk - 2*kn) + (-2*kn + nn)) cleanly:
  rw [Int.add_assoc (4 * (k * n)) (-(4 * (k * k))) ((4 * (k * k) + -(2 * (k * n))) + (-(2 * (k * n)) + n * n))]
  rw [Int.add_assoc (4 * (k * k)) (-(2 * (k * n))) (-(2 * (k * n)) + n * n)]
  rw [<- Int.add_assoc (-(4 * (k * k))) (4 * (k * k)) (-(2 * (k * n)) + (-(2 * (k * n)) + n * n))]
  rw [Int.add_left_neg, Int.zero_add]
  rw [<- Int.add_assoc (-(2 * (k * n))) (-(2 * (k * n))) (n * n)]
  rw [<- @Int.neg_add (2 * (k * n)) (2 * (k * n)), h24]
  rw [<- Int.add_assoc (4 * (k * n)) (-(4 * (k * n))) (n * n), Int.add_right_neg, Int.zero_add]

theorem indVarNum_le_quarter (n k : Int) : 4 * indVarNum n k <= n * n := by
  have h1 := Int.add_le_add_left (ms_sq_nonneg (2 * k - n)) (4 * indVarNum n k)
  rw [Int.add_zero] at h1
  rw [indVarNum_quad_max] at h1
  exact h1

theorem indVarNum_scale (s n k : Int) : indVarNum (s * n) (s * k) = s * s * indVarNum n k := by
  rw [indVarNum_factored, indVarNum_factored, <- Int.mul_sub s n k]
  rw [Int.mul_assoc s k (s * (n - k)), Int.mul_comm k (s * (n - k))]
  rw [Int.mul_assoc s (n - k) k, Int.mul_comm (n - k) k, <- Int.mul_assoc s s (k * (n - k))]

theorem depNum_nonneg {d nRes : Int} (h : nRes <= d) : 0 <= depNum d nRes :=
  Int.sub_nonneg_of_le h

theorem depNum_le_total {d nRes : Int} (hn : 0 <= nRes) : depNum d nRes <= d := by
  unfold depNum
  have h1 := Int.sub_le_sub_left hn d
  rw [Int.sub_zero] at h1
  exact h1

theorem depNum_indep (d : Int) : depNum d d = 0 := by
  unfold depNum
  exact Int.sub_self d

theorem depNum_determ (d : Int) : depNum d 0 = d := by
  unfold depNum
  exact Int.sub_zero d

theorem depNum_conservation (d nRes : Int) : depNum d nRes + nRes = d := by
  unfold depNum
  exact Int.sub_add_cancel d nRes

theorem depNum_mono_d {d1 d2 nRes : Int} (hd : d1 <= d2) : depNum d1 nRes <= depNum d2 nRes := by
  unfold depNum
  exact Int.sub_le_sub_right hd nRes

theorem depNum_anti_nRes {d r1 r2 : Int} (hr : r1 <= r2) : depNum d r2 <= depNum d r1 := by
  unfold depNum
  exact Int.sub_le_sub_left hr d

theorem depNum_scale (k d nRes : Int) : depNum (k * d) (k * nRes) = k * depNum d nRes := by
  unfold depNum
  exact (Int.mul_sub k d nRes).symm

theorem indVarNum_sample : indVarNum 4 2 = 4 := rfl

theorem indVarNum_edge_sample : indVarNum 4 1 = 3 := rfl

theorem depNum_sample : depNum 10 3 = 7 := rfl

end MetricSpaceDependenceBounds
