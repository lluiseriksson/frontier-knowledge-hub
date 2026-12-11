namespace ScepaSphericalChebyshevDil

theorem chebyshev_t2_at_endpoints (u : Int) (hu : u * u = 1) :
    2 * (u * u) - 1 = 1 := by rw [hu]; rfl

theorem chebyshev_t2_recurrence (u : Int) :
    2 * u * u - 1 = 2 * (u * u) - 1 := by
  rw [Int.mul_assoc 2 u u]

theorem chebyshev_t3_recurrence (u : Int) :
    2 * u * (2 * (u * u) - 1) - u = 4 * (u * u * u) - 3 * u := by
  rw [Int.mul_sub, Int.mul_one]
  have h4 : (2 * u) * (2 * (u * u)) = 4 * (u * u * u) := by
    have ha : (2 * u) * (2 * (u * u)) = (2 * 2) * (u * u * u) := by ac_rfl
    have h22 : (2 : Int) * 2 = 4 := rfl
    rw [ha, h22]
  have h3 : 2 * u + u = 3 * u := by
    have h1 : u = 1 * u := (Int.one_mul u).symm
    have ha : 2 * u + 1 * u = (2 + 1) * u := (Int.add_mul 2 1 u).symm
    have h21 : (2 : Int) + 1 = 3 := rfl
    rw [h21] at ha
    rw [← h1] at ha
    exact ha
  repeat rw [Int.sub_eq_add_neg]
  rw [h4, ← h3, Int.neg_add]
  ac_rfl

theorem base_m0_coeff_unchanged (c : Int) : c + 0 = c := Int.add_zero c

theorem schedule_endpoint_zero (lo hi : Int) :
    lo + (hi - lo) * 0 = lo := by rw [Int.mul_zero, Int.add_zero]

theorem schedule_endpoint_one (lo hi : Int) :
    lo + (hi - lo) * 1 = hi := by
  rw [Int.mul_one, Int.sub_eq_add_neg]
  have z : lo + -lo = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : lo + (hi + -lo) = hi + (lo + -lo) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem classifier_param_count_pos (t n h : Nat)
    (ht : 2 <= t) (hn : 0 < n) (hh : 0 < h + 1) :
    0 < (t - 1) * n * (h + 1) := by
  have ht1 : 0 < t - 1 := by
    have hs := Nat.sub_le_sub_right ht 1
    exact Nat.lt_of_lt_of_le (Nat.succ_pos 0) hs
  exact Nat.mul_pos (Nat.mul_pos ht1 hn) hh

theorem cls_avg_four_sum_id (c1 c2 c3 c4 : Int) :
    (c1 + c2) + (c3 + c4) = (c1 + c4) + (c2 + c3) := by ac_rfl

theorem classifier_reg_loss_nonneg (lce lanch lcos la lc : Int)
    (h1 : 0 <= lce) (h2 : 0 <= lanch) (h3 : 0 <= lcos) (ha : 0 <= la) (hc : 0 <= lc) :
    0 <= lce + (la * lanch + lc * lcos) :=
  Int.add_nonneg h1 (Int.add_nonneg (Int.mul_nonneg ha h2) (Int.mul_nonneg hc h3))

theorem spherical_cosine_reg_nonneg (c : Int) (h : c <= 1) :
    0 <= 1 - c := Int.sub_nonneg.mpr h

theorem nullspace_energy_ratio_monotone (e0 q : Int) (hq : 0 <= q) :
    e0 <= e0 + q := Int.le_add_of_nonneg_right hq

theorem domainnet_routing_gain : (9101 : Nat) > 8429 := Nat.le_add_right 8430 671

theorem domainnet_f1_gain : (8828 : Nat) > 8022 := Nat.le_add_right 8023 805

theorem domainnet_oracle_gain : (7545 : Nat) > 6911 := Nat.le_add_right 6912 633

theorem officehome_oracle_gain : (9130 : Nat) > 8860 := Nat.le_add_right 8861 269

theorem pacs_oracle_gain : (9954 : Nat) > 9884 := Nat.le_add_right 9885 69

theorem six_dil_benchmarks_count : (3 : Nat) + 3 = 6 := rfl

theorem backward_forgetting_diff (r_end r_diag : Int) :
    r_end - r_diag = -(r_diag - r_end) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem lora_rank_pos (r : Nat) (hr : 0 < r) : 0 < r := hr

theorem prototype_dot_upper_cauchy_two (x y : Int) (hx : x * x = 1) (hy : y * y = 1) :
    2 * (x * y) <= x * x + y * y := by
  have hsq : 0 <= (x - y) * (x - y) := match Int.le_total 0 (x - y) with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg (x - y) (x - y)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  have hexp : (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have hc : y * x = x * y := Int.mul_comm y x
    rw [hc]
    repeat rw [Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg]
    have hneg : -(x * y) + -(x * y) = -(2 * (x * y)) := by rw [← Int.neg_add, ← Int.two_mul]
    have har : (x * x + -(x * y)) + (-(x * y) + y * y) =
        (x * x + y * y) + (-(x * y) + -(x * y)) := by ac_rfl
    rw [har, hneg]
  rw [hx, hy] at hexp
  rw [hx, hy]
  exact Int.sub_nonneg.mp (by rw [← hexp]; exact hsq)

end ScepaSphericalChebyshevDil
