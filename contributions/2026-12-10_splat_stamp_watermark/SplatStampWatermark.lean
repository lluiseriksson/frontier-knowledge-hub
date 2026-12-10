namespace SplatStampWatermark

theorem alpha_composite_shift (a y t : Int) :
    ((1 - a) * y + a * t) - y = a * (t - y) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.one_mul]
  have e : (y + -(a * y) + a * t) + -y = (a * t + -(a * y)) + (y + -y) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem alpha_zero_preserves_view (y t : Int) :
    (1 - 0) * y + 0 * t = y := by
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem alpha_one_recovers_watermark (y t : Int) :
    (1 - 1) * y + 1 * t = t := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem alpha_composite_in_bounds (a y t : Int)
    (ha0 : 0 <= a) (ha1 : a <= 1) (hy : 0 <= y) (ht : 0 <= t) :
    0 <= (1 - a) * y + a * t :=
  Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le ha1) hy) (Int.mul_nonneg ha0 ht)

theorem alpha_composite_upper_unit (a y t u : Int)
    (ha0 : 0 <= a) (ha1 : a <= 1) (hy : y <= u) (ht : t <= u) :
    (1 - a) * y + a * t <= u := by
  have h1a : 0 <= 1 - a := Int.sub_nonneg_of_le ha1
  have m1 : (1 - a) * y <= (1 - a) * u := Int.mul_le_mul_of_nonneg_left hy h1a
  have m2 : a * t <= a * u := Int.mul_le_mul_of_nonneg_left ht ha0
  have hsum := Int.add_le_add m1 m2
  have e : (1 - a) * u + a * u = u := by
    rw [← Int.add_mul, Int.sub_add_cancel, Int.one_mul]
  rw [e] at hsum
  exact hsum

theorem mask_ring_disjoint_zero (a q : Int) (ha : a = 0 ∨ a = 1) :
    a * (q * (1 - a)) = 0 := by
  match ha with
  | Or.inl h => rw [h, Int.zero_mul]
  | Or.inr h => rw [h, Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem mask_partition_sum (a q : Int) :
    a * q + q * (1 - a) = q := by
  rw [Int.mul_comm a q, ← Int.mul_add, Int.add_comm a (1 - a), Int.sub_add_cancel, Int.mul_one]

theorem linf_budget_nonneg (eps : Int) (h : 0 <= eps) :
    -eps <= eps :=
  Int.le_trans (Int.neg_nonpos_of_nonneg h) h

theorem clip_preserves_linf_upper (x xs eps : Int)
    (h1 : xs <= x + eps) :
    xs - x <= eps := by
  have ht := Int.add_le_add_right h1 (-x)
  have e : x + eps + -x = eps + (x + -x) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at ht
  exact ht

theorem clip_preserves_linf_lower (x xs eps : Int)
    (h1 : x - eps <= xs) :
    -eps <= xs - x := by
  have ht := Int.add_le_add_right h1 (-x)
  have e : x - eps + -x = -eps + (x + -x) := by
    rw [Int.sub_eq_add_neg]
    ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at ht
  exact ht

theorem multi_view_count_pos (k : Nat) (hk : 1 <= k) :
    0 < k :=
  hk

theorem gaussian_count_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem bbox_width_nonneg (uLo uHi : Int) (h : uLo <= uHi) :
    0 <= uHi - uLo :=
  Int.sub_nonneg_of_le h

theorem opacity_bounded_unit (a : Int) (h0 : 0 <= a) (h1 : a <= 1) :
    0 <= a ∧ a <= 1 :=
  ⟨h0, h1⟩

theorem watermark_loss_sum_nonneg (lTar lBg : Int)
    (h1 : 0 <= lTar) (h2 : 0 <= lBg) :
    0 <= lTar + lBg :=
  Int.add_nonneg h1 h2

theorem expanded_box_contains_inner (q m : Int) (h : m <= q) :
    0 <= q - m :=
  Int.sub_nonneg_of_le h

theorem covariance_trace_nonneg (s1 s2 s3 : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) (h3 : 0 <= s3) :
    0 <= s1 + s2 + s3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem feed_forward_view_linearity (k1 k2 : Int) :
    (k1 + k2) = k2 + k1 :=
  Int.add_comm k1 k2

theorem invisible_perturbation_zero_delta (x : Int) :
    (x + 0) - x = 0 := by
  rw [Int.add_zero, Int.sub_self]

theorem single_view_identity : (1 : Nat) * 1 = 1 := rfl

end SplatStampWatermark
