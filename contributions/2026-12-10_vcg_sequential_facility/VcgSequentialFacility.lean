namespace VcgSequentialFacility

theorem five_over_154_cleared :
    (77 : Int) + 22 - 84 = 15 := rfl

theorem lcm_462_division_check : (15 : Nat) * 1 = 3 * 5 := rfl

theorem master_subproblem_sandwich (q z th : Int)
    (hl : q <= z) (hu : z <= th) :
    q <= th :=
  Int.le_trans hl hu

theorem leader_follower_complement (d f l : Int) (h : f + l = d) :
    f = d - l := by
  rw [← h, Int.add_sub_cancel]

theorem capture_ratio_pos_denom (num den : Int) (hn : 1 <= num) (hd : 0 <= den) :
    0 < num + den :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hn) (by
    have ht := Int.add_le_add_left hd num
    rw [Int.add_zero] at ht
    exact ht)

theorem relaxed_min_ge_full_min (mSub mFull : Int) (h : mFull <= mSub) :
    0 <= mSub - mFull :=
  Int.sub_nonneg_of_le h

theorem scenario_subset_cardinality (k m : Nat) (h : k <= m) :
    m - k + k = m :=
  Nat.sub_add_cancel h

theorem demand_weight_nonneg (di li : Int) (hd : 0 <= di) (hl : 0 <= li) :
    0 <= di * li :=
  Int.mul_nonneg hd hl

theorem symmetric_r_budget_sum (r x : Int) (hr : 0 <= r) (hx : 0 <= x) :
    r <= r * (1 + x) := by
  have h1 : 1 <= 1 + x := by
    have ht := Int.add_le_add_left hx 1
    rw [Int.add_zero] at ht
    exact ht
  have hm := Int.mul_le_mul_of_nonneg_left h1 hr
  rw [Int.mul_one] at hm
  exact hm

theorem facility_count_positive (r : Nat) (hr : 1 <= r) :
    2 <= 2 * r :=
  Nat.mul_le_mul_left 2 hr

theorem hypograph_epigraph_gap (th z : Int) (h : z <= th) :
    0 <= th - z :=
  Int.sub_nonneg_of_le h

theorem customer_utility_match_eleven : (1 : Nat) + 10 = 11 := rfl

theorem customer_utility_win_six : (2 : Nat) + 4 = 6 := rfl

theorem customer_utility_loss_twenty_one : (1 : Nat) + 20 = 21 := rfl

theorem binary_var_product_bound (x y : Int) (hx : 0 <= x) (hx1 : x <= 1) (hy : 0 <= y) :
    x * y <= y := by
  have _gx := hx
  have ht := Int.mul_le_mul_of_nonneg_right hx1 hy
  rw [Int.one_mul] at ht
  exact ht

theorem vcg_iteration_termination (it cap : Nat) (h : it <= cap) :
    it + 0 <= cap := by
  rw [Nat.add_zero]
  exact h

theorem zero_demand_node_contribution (l : Int) :
    (0 : Int) * l = 0 :=
  Int.zero_mul l

theorem scenario_cut_tight_slack (lam s : Int) (h : lam <= s) :
    0 <= s - lam :=
  Int.sub_nonneg_of_le h

theorem total_market_split_conservation (l f d : Int) (h : l + f = d) :
    l + f - d = 0 := by
  rw [h, Int.sub_self]

theorem follower_ten_times_scale : (10 : Nat) * 1 = 10 := rfl

end VcgSequentialFacility
