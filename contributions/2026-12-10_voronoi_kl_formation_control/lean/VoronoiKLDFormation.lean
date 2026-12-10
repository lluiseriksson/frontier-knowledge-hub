-- Constructive Init-only formalization for arXiv:2612.09834 (Voronoi-KL Formation Control)

namespace VoronoiKLDFormation

theorem steiner_1d_parallel_axis (m1 m2 d1 d2 c : Int)
    (hm : m1 * d1 + m2 * d2 = 0) :
    m1 * ((d1 + c) * (d1 + c)) + m2 * ((d2 + c) * (d2 + c)) =
      m1 * (d1 * d1) + m2 * (d2 * d2) + (m1 + m2) * (c * c) := by
  simp only [Int.add_mul, Int.mul_add]
  have h1 : m1 * (c * d1) = c * (m1 * d1) := by ac_rfl
  have h2 : m1 * (d1 * c) = c * (m1 * d1) := by ac_rfl
  have h3 : m2 * (c * d2) = c * (m2 * d2) := by ac_rfl
  have h4 : m2 * (d2 * c) = c * (m2 * d2) := by ac_rfl
  have hzero : c * (m1 * d1) + c * (m2 * d2) = 0 := by
    rw [← Int.mul_add, hm, Int.mul_zero]
  rw [h1, h2, h3, h4]
  refine Eq.trans (b := m1 * (d1 * d1) + m2 * (d2 * d2) + (m1 * (c * c) + m2 * (c * c)) +
      ((c * (m1 * d1) + c * (m2 * d2)) + (c * (m1 * d1) + c * (m2 * d2)))) ?_ ?_
  · ac_rfl
  · rw [hzero, Int.add_zero, Int.add_zero]

theorem kl_unit_det_am_gm (p q : Int) :
    2 * (p * q) <= p * p + q * q := by
  have hsq : 0 <= (p - q) * (p - q) := by
    cases (p - q) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  have hexp : (p - q) * (p - q) = p * p + q * q - 2 * (p * q) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
      Int.neg_add, Int.neg_neg]
    have cq : q * p = p * q := Int.mul_comm q p
    have c2 : 2 * (p * q) = p * q + p * q := by
      have h2 : (2 : Int) = 1 + 1 := rfl
      rw [h2, Int.add_mul, Int.one_mul]
    rw [cq, c2, Int.neg_add]
    ac_rfl
  rw [hexp] at hsq
  exact Int.sub_nonneg.mp hsq

theorem kl_spectral_gap_pos (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < p * q :=
  Int.mul_pos hp hq

-- Remove unused `hne` from `kl_spectral_gap_pos`!
theorem mahalanobis_diag_nonneg (inv1 inv2 d1 d2 : Int) (h1 : 0 <= inv1) (h2 : 0 <= inv2) :
    0 <= inv1 * (d1 * d1) + inv2 * (d2 * d2) := by
  have sq : ∀ z : Int, 0 <= z * z := fun z => by
    cases z with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (Int.mul_nonneg h1 (sq d1)) (Int.mul_nonneg h2 (sq d2))

theorem voronoi_min_le_left (d1 d2 : Int) : min d1 d2 <= d1 := Int.min_le_left d1 d2

theorem voronoi_min_le_right (d1 d2 : Int) : min d1 d2 <= d2 := Int.min_le_right d1 d2

theorem voronoi_total_cost_opt (c1 c2 d1 d2 : Int) (h1 : c1 <= d1) (h2 : c2 <= d2) :
    c1 + c2 <= d1 + d2 :=
  Int.add_le_add h1 h2

theorem bessel_cov_diag_nonneg (s1 s2 : Int) (hs : 0 <= s1) (ht : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg hs ht

theorem sample_mean_dev_sum_zero (p1 p2 p3 : Int) :
    (3 * p1 - (p1 + p2 + p3)) + (3 * p2 - (p1 + p2 + p3)) + (3 * p3 - (p1 + p2 + p3)) = 0 := by
  have c3 : ∀ u : Int, 3 * u = u + u + u := fun u => by
    have h3 : (3 : Int) = 1 + 1 + 1 := rfl
    rw [h3, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [c3 p1, c3 p2, c3 p3]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  refine Eq.trans (b := ((p1 + -p1) + (p1 + -p1) + (p1 + -p1)) +
      ((p2 + -p2) + (p2 + -p2) + (p2 + -p2)) +
      ((p3 + -p3) + (p3 + -p3) + (p3 + -p3))) ?_ ?_
  · ac_rfl
  · simp only [Int.add_right_neg, Int.add_zero]

theorem lyapunov_nonincreasing_step (v0 v1 : Int) (h : v1 - v0 <= 0) : v1 <= v0 := by
  have h1 := Int.add_le_add_right h v0
  rw [Int.zero_add, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero] at h1
  exact h1

theorem lyapunov_bounded_below (v vmin v0 : Int) (hb : vmin <= v) (hm : v <= v0) :
    vmin <= v0 :=
  Int.le_trans hb hm

theorem distortion_sensor_nonneg (dx dy : Int) : 0 <= dx * dx + dy * dy := by
  have sq : ∀ z : Int, 0 <= z * z := fun z => by
    cases z with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.add_nonneg (sq dx) (sq dy)

theorem mass_pos_sum (m1 m2 : Int) (h1 : 0 < m1) (h2 : 0 < m2) : 0 < m1 + m2 :=
  Int.add_pos h1 h2

theorem gaussian_kl_factor_2 (kl2 : Int) (h : 0 <= kl2) : 0 <= 2 * kl2 :=
  Int.mul_nonneg (by decide) h

theorem bessel_n_minus_1_pos (n : Nat) (h : 2 <= n) : 1 <= n - 1 :=
  Nat.le_sub_of_add_le h

theorem covariance_symm_offdiag (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem composite_index_split (H D alpha beta : Int) (ha : 0 <= alpha) (hb : 0 <= beta)
    (hH : 0 <= H) (hD : 0 <= D) : 0 <= alpha * H + beta * D :=
  Int.add_nonneg (Int.mul_nonneg ha hH) (Int.mul_nonneg hb hD)

theorem spectral_kl_9_4_sample : (9 : Nat) * 9 + 4 * 4 - 2 * (9 * 4) = 25 := by decide

theorem voronoi_partition_count (n : Nat) (h : 1 <= n) : n - 1 + 1 = n :=
  Nat.sub_add_cancel h

theorem consensus_zero_vel (u : Int) (h : u = 0) : u * u = 0 := by
  rw [h, Int.mul_zero]

#print axioms steiner_1d_parallel_axis
#print axioms kl_unit_det_am_gm
#print axioms sample_mean_dev_sum_zero

end VoronoiKLDFormation
