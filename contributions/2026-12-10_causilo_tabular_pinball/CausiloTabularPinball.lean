namespace CausiloTabularPinball

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem pinball_pos_branch_nonneg (t u : Int)
    (ht : 0 <= t) (hu : 0 <= u) :
    0 <= t * u :=
  Int.mul_nonneg ht hu

theorem pinball_neg_branch_nonneg (t u : Int)
    (ht : t <= 1) (hu : u <= 0) :
    0 <= (t - 1) * u := by
  have h1 : t - 1 <= 0 := Int.sub_nonpos_of_le ht
  have h2 : 0 <= -(t - 1) := Int.neg_nonneg_of_nonpos h1
  have h3 : 0 <= -u := Int.neg_nonneg_of_nonpos hu
  have hm : (-(t - 1)) * (-u) = (t - 1) * u := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [<- hm]
  exact Int.mul_nonneg h2 h3

theorem quantile_level_interval (k m : Int)
    (hk : 0 <= k) (hkm : k <= m) :
    0 <= m - k := by
  have _hk := hk
  exact Int.sub_nonneg_of_le hkm

theorem trimmed_count_positive (e t : Nat) (h : 2 * t < e) :
    0 < e - 2 * t :=
  Nat.sub_pos_of_lt h

theorem trimmed_sum_lower_bound (k lo q1 q2 : Int)
    (h1 : lo <= q1) (h2 : lo <= q2) (hk : k = 2) :
    k * lo <= q1 + q2 := by
  rw [hk, Int.two_mul]
  exact Int.add_le_add h1 h2

theorem trimmed_sum_upper_bound (hi q1 q2 : Int)
    (h1 : q1 <= hi) (h2 : q2 <= hi) :
    q1 + q2 <= 2 * hi := by
  rw [Int.two_mul]
  exact Int.add_le_add h1 h2

theorem robust_view_denom_pos (r : Int) :
    0 < 9 + r * r :=
  Int.lt_of_lt_of_le (Int.le.intro 8 rfl : (0 : Int) < 9) (Int.le_add_of_nonneg_right (sq_nonneg r))

theorem robust_view_saturation_bound (r : Int) :
    9 * (r * r) < 9 * (9 + r * r) := by
  have h1 : r * r < 9 + r * r := by
    have hz : (0 : Int) < 9 := Int.le.intro 8 rfl
    have hadd := Int.add_lt_add_right hz (r * r)
    rw [Int.zero_add] at hadd
    exact hadd
  exact Int.mul_lt_mul_of_pos_left h1 (Int.le.intro 8 rfl : (0 : Int) < 9)

theorem permutation_sum_three (a b c : Int) :
    a + b + c = c + a + b := by
  ac_rfl

theorem feature_clip_lower (u a c : Int) (h : a <= c) :
    0 <= c - a := by
  have _hu := u
  exact Int.sub_nonneg_of_le h

theorem feature_clip_upper (u b c : Int) (h : c <= b) :
    0 <= b - c := by
  have _hu := u
  exact Int.sub_nonneg_of_le h

theorem ensemble_size_nonempty (e : Nat) : 0 < e + 1 := Nat.zero_lt_succ e

theorem quantile_grid_midpoint : (1 : Nat) + 999 = 1000 := rfl

theorem tail_shift_zero_fixed (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem bounded_scale_factor_pos (l : Nat) (hl : 1 <= l) :
    0 < l :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hl

theorem classification_query_count_pos (q : Nat) : 0 < q + 1 := Nat.zero_lt_succ q

theorem logits_mean_scaling (k s : Int) (h : k = s) :
    k - s = 0 := by
  rw [h, Int.sub_self]

theorem context_query_split (nc nq ntot : Nat) (h : nc + nq = ntot) :
    ntot - nc = nq := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem pinball_zero_residual (t : Int) : t * 0 = 0 := Int.mul_zero t

theorem regression_grid_symmetry (k : Int) :
    k + (1000 - k) = 1000 := by
  simp only [Int.sub_eq_add_neg]
  have g : k + (1000 + -k) = 1000 + (k + -k) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

end CausiloTabularPinball
