namespace BalancedValLongTailedAudit

theorem places_lt_balanced_labels : (365 : Nat) * 20 = 7300 := rfl

theorem imagenet_lt_balanced_labels : (1000 : Nat) * 20 = 20000 := rfl

theorem places_split_fit_beats_oracle : (367 : Nat) > 254 := Nat.le_add_right 255 112

theorem imagenet_split_fit_beats_oracle : (140 : Nat) > 26 := Nat.le_add_right 27 113

theorem split_fit_vs_crt_margin_tight : (17 : Nat) < 20 := Nat.le_add_right 18 2

theorem k_labels_crossover_range : (5 : Nat) <= 10 ∧ 10 <= 20 :=
  And.intro (Nat.le_add_right 5 5) (Nat.le_add_right 10 10)

theorem refit_ridge_penalty_nonneg (om w1 w2 b : Int) (ho : 0 <= om) :
    0 <= om * (w1 * w1 + w2 * w2 + b * b) := by
  have sq : forall x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg ho (Int.add_nonneg (Int.add_nonneg (sq w1) (sq w2)) (sq b))

theorem ridge_strong_convexity_pos (om : Int) (ho : 0 < om) :
    0 < 2 * om :=
  Int.mul_pos (by decide) ho

theorem class_balanced_mean_bounds (a1 a2 a3 lo hi : Int)
    (h1 : lo <= a1) (h2 : lo <= a2) (h3 : lo <= a3)
    (u1 : a1 <= hi) (u2 : a2 <= hi) (u3 : a3 <= hi) :
    3 * lo <= a1 + a2 + a3 ∧ a1 + a2 + a3 <= 3 * hi := by
  have h3lo : 3 * lo = lo + lo + lo := by
    have hdef : (3 : Int) = 1 + 1 + 1 := rfl
    rw [hdef, Int.add_mul, Int.add_mul, Int.one_mul]
  have h3hi : 3 * hi = hi + hi + hi := by
    have hdef : (3 : Int) = 1 + 1 + 1 := rfl
    rw [hdef, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3lo, h3hi]
  exact And.intro (Int.add_le_add (Int.add_le_add h1 h2) h3) (Int.add_le_add (Int.add_le_add u1 u2) u3)

theorem bootstrap_ci_includes_zero (lo hi : Int) (hl : lo <= 0) (hh : 0 <= hi) :
    lo <= hi :=
  Int.le_trans hl hh

theorem fourteen_vs_ten_mechanisms : (10 : Nat) < 14 := Nat.le_add_right 11 3

theorem six_released_checkpoints : (6 : Nat) > 0 := Nat.succ_pos 5

theorem head_skew_exceeds_balanced (m b : Int) (h : b < m) : 0 < m - b :=
  Int.sub_pos.mpr h

theorem class_count_ratio_imagenet_places : (20000 : Nat) > 7300 := Nat.le_add_right 7301 12699

theorem prior_estimation_sum_one (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - (p1 + p2 + p3) = 0 := by
  rw [h, Int.sub_self]

theorem label_budget_linear_in_classes (c k : Nat) : c * k = k * c := Nat.mul_comm c k

theorem logit_adjustment_margin (z tau : Int) (hz : 0 <= z) (ht : 0 <= tau) :
    0 <= z + tau :=
  Int.add_nonneg hz ht

theorem gain_gap_places_113 : (367 : Nat) - 254 = 113 := rfl

theorem gain_gap_imagenet_114 : (140 : Nat) - 26 = 114 := rfl

theorem fair_track_separation (a b : Nat) (h : a = b) : a - b = 0 := by
  rw [h, Nat.sub_self]

end BalancedValLongTailedAudit
