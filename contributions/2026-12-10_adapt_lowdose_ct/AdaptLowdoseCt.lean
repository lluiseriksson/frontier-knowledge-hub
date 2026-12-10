namespace AdaptLowdoseCt

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem weighted_restoration_nonneg (m d : Int) (hm : 0 <= m) :
    0 <= m * (d * d) :=
  Int.mul_nonneg hm (sq_nonneg d)

theorem bidirectional_loss_nonneg (t1 t2 t3 lb lc : Int)
    (h1 : 0 <= t1) (h2 : 0 <= t2) (h3 : 0 <= t3) (hlb : 0 <= lb) (hlc : 0 <= lc) :
    0 <= t1 + lb * t2 + lc * t3 :=
  Int.add_nonneg (Int.add_nonneg h1 (Int.mul_nonneg hlb h2)) (Int.mul_nonneg hlc h3)

theorem inverse_deformation_cancel (u : Int) :
    (u + (-u)) * (u + (-u)) = 0 := by
  rw [Int.add_right_neg, Int.mul_zero]

theorem discrepancy_alignment_symm (a b : Int) :
    (a - b) * (a - b) = (b - a) * (b - a) := by
  have hflip : a - b = -(b - a) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    exact Int.add_comm a (-b)
  rw [hflip]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem exact_restoration_zero (x : Int) :
    (x - x) * (x - x) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem l1_sparsity_penalty_nonneg (lam da : Int) (hl : 0 <= lam) (hd : 0 <= da) :
    0 <= lam * da :=
  Int.mul_nonneg hl hd

theorem noise_variance_additive (s1 s2 : Int) :
    0 <= s1 * s1 + s2 * s2 :=
  Int.add_nonneg (sq_nonneg s1) (sq_nonneg s2)

theorem dose_reduction_ratio (n1 n2 : Int) (h : n1 <= n2) :
    0 <= n2 - n1 :=
  Int.sub_nonneg_of_le h

theorem mask_indicator_binary (m : Int) (h0 : 0 <= m) (h1 : m <= 1) :
    0 <= m * (1 - m) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem slice_window_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem warp_consistency_margin (r thr : Int) (h : r <= thr) :
    0 <= thr - r :=
  Int.sub_nonneg_of_le h

theorem anatomical_prior_telescoping (x0 x1 x2 : Int) :
    (x1 - x0) + (x2 - x1) = x2 - x0 := by
  simp only [Int.sub_eq_add_neg]
  have g : x1 + -x0 + (x2 + -x1) = x2 + -x0 + (x1 + -x1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem threshold_three_mad_nonneg (sig : Int) (hs : 0 <= sig) :
    0 <= 3 * sig :=
  Int.mul_nonneg (Int.le.intro 3 rfl) hs

theorem sinogram_energy_bound (e1 e2 : Int) (h1 : e1 <= e2) (h0 : 0 <= e1) :
    0 <= e2 :=
  Int.le_trans h0 h1

theorem bilinear_interp_convex (a b c : Int) (h : a + b = 1) :
    1 - a = b := by
  have _c := c
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem frame_index_ordered (t k : Nat) :
    t <= t + k :=
  Nat.le_add_right t k

theorem smoothness_regularization_nonneg (u1 u2 : Int) :
    0 <= (u1 - u2) * (u1 - u2) :=
  sq_nonneg (u1 - u2)

theorem projection_data_match (z x : Int) (h : z = x) :
    z - x = 0 := by
  rw [h, Int.sub_self]

theorem ct_pixel_count_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem noise_expectation_zero (e : Int) :
    e + (-e) = 0 :=
  Int.add_right_neg e

end AdaptLowdoseCt
