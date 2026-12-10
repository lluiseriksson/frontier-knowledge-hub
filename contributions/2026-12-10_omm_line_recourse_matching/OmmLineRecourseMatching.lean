namespace OmmLineRecourseMatching

theorem opt_disjoint_superadditivity (o1 o2 oub : Int) (h : o1 + o2 <= oub) :
    0 <= oub - (o1 + o2) :=
  Int.sub_nonneg_of_le h

theorem competitive_ratio_bound (cost opt : Int)
    (hc : cost <= 4 * opt) :
    cost <= 2 * (2 * opt) := by
  have p4 : (4 : Int) * opt = 2 * (2 * opt) := by
    have h : (4 : Int) = 2 * 2 := rfl
    rw [h, Int.mul_assoc]
  rw [← p4]
  exact hc

theorem recourse_step_monotone (r_prev step r_cur : Nat)
    (h : r_prev + step = r_cur) :
    r_prev <= r_cur := by
  rw [← h]
  exact Nat.le_add_right r_prev step

theorem augmenting_path_cardinality (m : Nat) :
    (m + 2) - 1 = m + 1 := by
  have p2 : (2 : Nat) = 1 + 1 := rfl
  rw [p2, ← Nat.add_assoc m 1 1, Nat.add_sub_cancel]

theorem metric_line_triangle (x y z : Int) :
    (y - x) + (z - y) = z - x := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have zy : y + -y = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (y + -x) + (z + -y) = z + (y + -y) + -x := by ac_rfl
  rw [har, zy, Int.add_zero]

theorem epsilon_above_zero (eps : Int) (h : 0 < eps) :
    3 < 3 + eps :=
  Int.lt_add_of_pos_right 3 h

theorem cumulative_recourse_nonneg (t : Nat) :
    0 <= t :=
  Nat.zero_le t

theorem matching_size_conservation (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem amortized_bound_le_total (sum_rec n bound : Nat)
    (h : sum_rec <= n * bound) :
    sum_rec <= n * bound + 1 :=
  Nat.le_trans h (Nat.le_succ (n * bound))

theorem server_request_bijection_size (n : Nat) :
    n * 1 = n :=
  Nat.mul_one n

theorem segment_cost_add_comm (c1 c2 : Int) :
    c1 + c2 = c2 + c1 :=
  Int.add_comm c1 c2

theorem segment_cost_assoc (c1 c2 c3 : Int) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Int.add_assoc c1 c2 c3

theorem irrevocable_matching_lower (k : Nat) (hk : 1 <= k) :
    0 < k :=
  hk

theorem net_augment_cost_diff (p : Int) :
    p - p = 0 :=
  Int.sub_self p

theorem phase_length_pos (b : Nat) :
    0 < b + 1 :=
  Nat.succ_pos b

theorem line_distance_nonneg (d : Int) :
    0 <= d * d := by
  match Int.le_total 0 d with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem online_step_advance (t : Nat) :
    t < t + 1 :=
  Nat.lt_succ_self t

theorem auxiliary_matching_balance (a b rem : Nat) (h : a + b = rem) :
    rem - b = a := by
  rw [← h, Nat.add_sub_cancel]

theorem potential_shift_cancel (p dp : Int) :
    (p + dp) - dp = p :=
  Int.add_sub_cancel p dp

theorem minimum_n_two_servers : (2 : Nat) <= 2 := Nat.le_refl 2

end OmmLineRecourseMatching
