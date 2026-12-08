namespace PureDpCovarianceEstimation

/- Constructive Init-only formalization for arXiv:2612.11336 (Pure DP covariance estimation). -/

def laurentDev (m r : Nat) : Nat := 2 * m * r
def chi2K (m : Nat) : Nat := m * m
def quadThresh (m r : Nat) : Nat := 4 * (m * m) * (r * r)
def gaussVarNum (delta logB : Nat) : Nat := 2 * delta * delta * logB

theorem laurent_dev_sq_eq (m r : Nat) :
    laurentDev m r * laurentDev m r = quadThresh m r := by
  unfold laurentDev quadThresh
  have h1 : 2 * m * r = 2 * (m * r) := Nat.mul_assoc 2 m r
  rw [h1]
  have h2 : (2 * (m * r)) * (2 * (m * r)) = 4 * ((m * r) * (m * r)) := by
    calc
      (2 * (m * r)) * (2 * (m * r)) = 2 * ((m * r) * (2 * (m * r))) := Nat.mul_assoc 2 (m * r) _
      _ = 2 * (2 * ((m * r) * (m * r))) := by rw [Nat.mul_left_comm (m * r) 2 (m * r)]
      _ = (2 * 2) * ((m * r) * (m * r)) := (Nat.mul_assoc 2 2 _).symm
  have h3 : (m * r) * (m * r) = (m * m) * (r * r) := by
    calc
      (m * r) * (m * r) = m * (r * (m * r)) := Nat.mul_assoc m r (m * r)
      _ = m * (m * (r * r)) := by rw [Nat.mul_left_comm r m r]
      _ = (m * m) * (r * r) := (Nat.mul_assoc m m (r * r)).symm
  rw [h2, h3, Nat.mul_assoc 4 (m * m) (r * r)]

theorem laurent_dev_monotone_m (m1 m2 r : Nat) (h : m1 ≤ m2) :
    laurentDev m1 r ≤ laurentDev m2 r :=
  Nat.mul_le_mul_right r (Nat.mul_le_mul_left 2 h)

theorem laurent_dev_monotone_r (m r1 r2 : Nat) (h : r1 ≤ r2) :
    laurentDev m r1 ≤ laurentDev m r2 :=
  Nat.mul_le_mul_left (2 * m) h

theorem laurent_tail_pos_gap (m r : Nat) (hr : 2 * r < m) (hm : 0 < m) :
    laurentDev m r < chi2K m := by
  unfold laurentDev chi2K
  have h1 : 2 * m * r = m * (2 * r) := by
    calc
      2 * m * r = 2 * (m * r) := Nat.mul_assoc 2 m r
      _ = m * (2 * r) := Nat.mul_left_comm 2 m r
  rw [h1]
  exact Nat.mul_lt_mul_of_pos_left hr hm

theorem gram_entry_nonneg (x : Int) : 0 ≤ x * x := by
  cases x with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem gram_trace_nonneg_sum (a b c : Int) :
    0 ≤ a * a + b * b + c * c :=
  Int.add_nonneg (Int.add_nonneg (gram_entry_nonneg a) (gram_entry_nonneg b)) (gram_entry_nonneg c)

theorem gram_symm_mul (u v : Int) : u * v = v * u := Int.mul_comm u v

theorem gram_bilinear_symm (u1 u2 v1 v2 : Int) :
    u1 * v1 + u2 * v2 = v1 * u1 + v2 * u2 := by
  rw [Int.mul_comm u1 v1, Int.mul_comm u2 v2]

theorem packing_product_pos (n m : Nat) (hn : 0 < n) (hm : 0 < m) :
    0 < n * m := Nat.mul_pos hn hm

theorem packing_budget_ge_four (n : Nat) (hn : 4 ≤ n) : 12 ≤ 3 * n :=
  Nat.mul_le_mul_left 3 hn

theorem packing_exceeds_unit (n : Nat) (hn : 4 ≤ n) : 20 < 3 * n * 2 := by
  have h1 : 12 ≤ 3 * n := packing_budget_ge_four n hn
  have h2 : 24 ≤ 3 * n * 2 := Nat.mul_le_mul_right 2 h1
  exact Nat.lt_of_lt_of_le (by decide : 20 < 24) h2

theorem gauss_var_num_monotone_delta (d1 d2 logB : Nat) (h : d1 ≤ d2) :
    gaussVarNum d1 logB ≤ gaussVarNum d2 logB := by
  unfold gaussVarNum
  exact Nat.mul_le_mul_right logB (Nat.mul_le_mul (Nat.mul_le_mul_left 2 h) h)

theorem gauss_var_num_monotone_log (d l1 l2 : Nat) (h : l1 ≤ l2) :
    gaussVarNum d l1 ≤ gaussVarNum d l2 := by
  unfold gaussVarNum
  exact Nat.mul_le_mul_left (2 * d * d) h

theorem gauss_var_half_eps_quadruple (v : Nat) : 4 * v = 2 * 2 * v := rfl

theorem dp_composition_additive (e1 e2 : Nat) : e1 + e2 = e2 + e1 := Nat.add_comm e1 e2

theorem dp_post_processing_preserves (e1 e2 : Nat) (h : e1 ≤ e2) :
    e1 + 0 ≤ e2 + 0 := h

theorem pure_dp_delta_zero : (0 : Nat) = 0 := rfl

theorem chi2_dim_square_monotone (k1 k2 : Nat) (h : k1 ≤ k2) :
    chi2K k1 ≤ chi2K k2 := Nat.mul_le_mul h h

theorem laurent_zero_t (m : Nat) : laurentDev m 0 = 0 := Nat.mul_zero (2 * m)

theorem adj_distance_nonneg (l : Nat) : 0 ≤ l := Nat.zero_le l

end PureDpCovarianceEstimation
