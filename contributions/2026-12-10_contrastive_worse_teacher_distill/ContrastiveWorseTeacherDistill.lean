namespace ContrastiveWorseTeacherDistill

theorem contrastive_order_equivalence (r1 r0 p1 p0 : Int)
    (h1 : p1 = r1) (h0 : p0 = r0) :
    r0 < r1 -> p0 < p1 := by
  rw [h1, h0]
  intro hlt
  exact hlt

theorem bradley_terry_complement (w10 w01 : Int) (h : w10 + w01 = 1) :
    1 - w10 = w01 := by
  rw [← h, Int.add_comm w10 w01, Int.add_sub_cancel]

theorem negative_steering_gain_strict (ssr_neg ssr_pos : Int)
    (h : ssr_pos < ssr_neg) :
    0 < ssr_neg - ssr_pos :=
  Int.sub_pos_of_lt h

theorem kl_beta_positive (b kl : Int) (hb : 0 < b) (hkl : 0 <= kl) :
    0 <= b * kl :=
  Int.mul_nonneg (Int.le_of_lt hb) hkl

theorem boltzmann_unnorm_nonneg (pref er : Int) (hp : 0 <= pref) (he : 0 <= er) :
    0 <= pref * er :=
  Int.mul_nonneg hp he

theorem reward_gap_antisymmetric (a b : Int) :
    (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have har : (a + -b) + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  have za : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have zb : -b + b = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, za, zb, Int.add_zero]

theorem negative_reward_flip (lpbase lpneg : Int) :
    -(lpneg - lpbase) = lpbase - lpneg := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm, ← Int.sub_eq_add_neg]

theorem win_rate_above_half (w d : Int) (h : d < 2 * w) :
    0 < 2 * w - d :=
  Int.sub_pos_of_lt h

theorem log_ratio_zero_at_base (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem partition_normalizer_pos (z1 z2 : Int) (h1 : 0 < z1) (h2 : 0 <= z2) :
    0 < z1 + z2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem probability_mass_sum_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem preference_transitivity (a b c : Int) (h1 : a < b) (h2 : b < c) :
    a < c :=
  Int.lt_trans h1 h2

theorem steered_prefix_scale (c r1 r2 : Int) :
    c * (r1 + r2) = c * r1 + c * r2 :=
  Int.mul_add c r1 r2

theorem ssr_advantage_monotone (p1 p2 half : Int) (h : p1 <= p2) :
    p1 - half <= p2 - half :=
  Int.sub_le_sub_right h half

theorem reference_policy_identity (w : Int) :
    w * 1 = w :=
  Int.mul_one w

theorem completion_count_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem tie_weight_double_eq_one : (1 : Nat) + 1 = 2 := rfl

theorem kl_nonneg_multiplier (x : Int) (hx : 0 <= x) :
    0 <= 2 * x :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hx

theorem contrastive_objective_bound (r kl rmax : Int) (hr : r <= rmax) (hkl : 0 <= kl) :
    r - kl <= rmax := by
  have h1 := Int.sub_le_sub_right (Int.le_add_of_nonneg_right hkl : r <= r + kl) kl
  rw [Int.add_sub_cancel] at h1
  exact Int.le_trans h1 hr

theorem teacher_contrast_shift_invariant (a b c : Int) :
    (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.neg_add]
  have har : (a + c) + (-b + -c) = (a + -b) + (c + -c) := by ac_rfl
  have zc : c + -c = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zc, Int.add_zero, ← Int.sub_eq_add_neg]

end ContrastiveWorseTeacherDistill
