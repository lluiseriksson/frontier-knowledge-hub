namespace SparseColoredHammingApprox

theorem hamming_match_complement (s mcount m : Nat) (h : s + mcount = m) :
    m - mcount = s := by
  rw [← h, Nat.add_sub_cancel]

theorem hamming_upper_pattern_len (s mcount m : Nat) (h : s + mcount = m) :
    s <= m := by
  have hle : s <= s + mcount := Nat.le_add_right s mcount
  rw [h] at hle
  exact hle

theorem approx_sandwich_bound (s seps sup : Int) (h1 : s <= seps) (h2 : seps <= sup) :
    s <= sup :=
  Int.le_trans h1 h2

theorem approx_excess_nonneg (s seps : Int) (h : s <= seps) :
    0 <= seps - s :=
  Int.sub_nonneg_of_le h

theorem bernoulli_variance_weight_nonneg (p : Int) (h0 : 0 <= p) (h1 : p <= 1) :
    0 <= p * (1 - p) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem second_moment_decomposition_nonneg (p a n : Int)
    (hp0 : 0 <= p) (hp1 : p <= 1) (ha : 0 <= a) (hn : 0 <= n) :
    0 <= p * p * a + p * (1 - p) * n :=
  Int.add_nonneg
    (Int.mul_nonneg (Int.mul_nonneg hp0 hp0) ha)
    (Int.mul_nonneg (Int.mul_nonneg hp0 (Int.sub_nonneg_of_le hp1)) hn)

theorem shift_count_range (n m : Nat) (h : m <= n) :
    0 <= n - m := by
  have _h := h
  exact Nat.zero_le (n - m)

theorem sparse_marking_budget (q h : Nat) :
    0 <= 8 * q * h :=
  Nat.zero_le (8 * q * h)

theorem reference_window_subset (diff b : Nat) (h : 4 * diff <= b) :
    diff <= 4 * diff -> diff <= b := by
  intro hd
  exact Nat.le_trans hd h

theorem frequency_group_cap (q j u : Nat) (h : q * j <= u) :
    0 <= u - q * j := by
  have _h := h
  exact Nat.zero_le (u - q * j)

theorem batch_convolution_step (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem match_zero_when_disjoint (m : Nat) :
    m - 0 = m :=
  Nat.sub_zero m

theorem exception_threshold_monotone (h1 h2 : Nat) (h : h1 <= h2) :
    h1 + 1 <= h2 + 1 :=
  Nat.add_le_add_right h 1

theorem color_bucket_partition (c1 c2 c3 : Nat) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

theorem deterministic_offset_pos (b : Nat) :
    0 < b + 1 :=
  Nat.succ_pos b

theorem weighted_fft_term_nonneg (w norm : Int) (hw : 0 <= w) (hn : 0 <= norm) :
    0 <= w * norm :=
  Int.mul_nonneg hw hn

theorem affine_mask_identity_diff (x y : Int) (h : x = y) :
    x - y = 0 := by
  rw [h, Int.sub_self]

theorem text_window_valid_index (i m n : Nat) (h : i + m <= n) :
    i <= n :=
  Nat.le_trans (Nat.le_add_right i m) h

theorem shift_zero_self_dist (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem poly_convolution_degree_add (d1 d2 : Nat) :
    0 <= d1 + d2 :=
  Nat.zero_le (d1 + d2)

end SparseColoredHammingApprox
