namespace MassiveMimoMaxMinPenalty

theorem max_min_penalty_nonneg (r_mm c_eq : Int) (h : r_mm <= c_eq) :
    0 <= c_eq - r_mm :=
  Int.sub_nonneg_of_le h

theorem active_waterfilling_excess (rho thresh : Int) (h : thresh < rho) :
    0 < rho - thresh :=
  Int.sub_pos_of_lt h

theorem am_gm_two_users_sq (x1 x2 : Int) :
    4 * (x1 * x2) <= (x1 + x2) * (x1 + x2) := by
  have hd : 0 <= (x1 - x2) * (x1 - x2) := by
    match Int.le_total 0 (x1 - x2) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h4eq : 4 * (x1 * x2) = (x1 * x2 + x1 * x2) + (x1 * x2 + x1 * x2) := by
    have h2m : 2 * (x1 * x2) = x1 * x2 + x1 * x2 := Int.two_mul (x1 * x2)
    have h4m : (4 : Int) = 2 * 2 := rfl
    rw [h4m, Int.mul_assoc, Int.two_mul, h2m]
  have hinv : -(x1 * x2) + x1 * x2 = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have hid : (x1 + x2) * (x1 + x2) = (x1 - x2) * (x1 - x2) + 4 * (x1 * x2) := by
    rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.neg_mul, Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg, h4eq, Int.mul_comm x2 x1]
    have hlhs :
        (x1 * x1 + -(x1 * x2) + (-(x1 * x2) + x2 * x2)) + ((x1 * x2 + x1 * x2) + (x1 * x2 + x1 * x2)) =
        (x1 * x1 + x2 * x2) + (((-(x1 * x2) + x1 * x2) + (-(x1 * x2) + x1 * x2)) + (x1 * x2 + x1 * x2)) := by
      ac_rfl
    have hrhs :
        x1 * x1 + x1 * x2 + (x1 * x2 + x2 * x2) =
        (x1 * x1 + x2 * x2) + (x1 * x2 + x1 * x2) := by
      ac_rfl
    rw [hlhs, hrhs, hinv, Int.zero_add, Int.zero_add]
  rw [hid]
  exact Int.le_add_of_nonneg_left hd

theorem zf_dof_excess_pos (m k : Nat) (h : k + 1 <= m) :
    0 < m - k := by
  have hm : k < m := h
  exact Nat.sub_pos_of_lt hm

theorem covariance_denom_pos (nu : Nat) :
    0 < nu + 2 :=
  Nat.succ_pos (nu + 1)

theorem variance_denom_pos (nu : Nat) (h : 2 <= nu) :
    0 < 2 * (nu - 1) := by
  have hn : 1 <= nu - 1 := by
    have hnu : nu = (nu - 2) + 2 := (Nat.sub_add_cancel h).symm
    rw [hnu]
    exact Nat.succ_le_succ (Nat.zero_le (nu - 2))
  exact Nat.mul_pos (Nat.succ_pos 1) hn

theorem quad_fluctuation_sum_nonneg (d1 d2 : Int) :
    0 <= d1 * d1 + d2 * d2 := by
  have h1 : 0 <= d1 * d1 := by
    match Int.le_total 0 d1 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= d2 * d2 := by
    match Int.le_total 0 d2 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem snr_rho_pos (rho : Int) (h : 0 < rho) :
    0 < rho + rho :=
  Int.add_pos h h

theorem sum_rate_bound (rk rtot : Int) (h : rk <= rtot) :
    0 <= rtot - rk :=
  Int.sub_nonneg_of_le h

theorem min_rate_le_average (rmin rtot k : Int)
    (hk : 0 <= k) (h : k * rmin <= rtot) :
    0 <= rtot - k * rmin := by
  have _hk := hk
  exact Int.sub_nonneg_of_le h

theorem user_count_ge_two (k : Nat) (h : 2 <= k) :
    1 <= k :=
  Nat.le_trans (Nat.le_succ 1) h

theorem max_x_gap_nonneg (xmax xj : Int) (h : xj <= xmax) :
    0 <= xmax - xj :=
  Int.sub_nonneg_of_le h

theorem inverse_gain_product_pos (g : Int) (h : 0 < g) :
    0 < g * g :=
  Int.mul_pos h h

theorem correlation_lt_one (nu : Nat) :
    1 < nu + 2 :=
  Nat.succ_lt_succ (Nat.succ_pos nu)

theorem rayleigh_dof_identity (m k : Nat) (h : k <= m) :
    (m - k) + k = m :=
  Nat.sub_add_cancel h

theorem equal_channel_zero_penalty (r : Int) :
    r - r = 0 :=
  Int.sub_self r

theorem power_region_monotone (p1 p2 s : Int) (h : p1 <= p2) :
    p1 + s <= p2 + s :=
  Int.add_le_add_right h s

theorem antenna_count_add (m1 m2 : Nat) :
    m1 + m2 = m2 + m1 :=
  Nat.add_comm m1 m2

theorem fairness_budget_split (b1 b2 b3 : Nat) :
    (b1 + b2) + b3 = b1 + (b2 + b3) :=
  Nat.add_assoc b1 b2 b3

theorem zero_power_zero_rate : (1 : Int) - 1 = 0 := rfl

end MassiveMimoMaxMinPenalty
