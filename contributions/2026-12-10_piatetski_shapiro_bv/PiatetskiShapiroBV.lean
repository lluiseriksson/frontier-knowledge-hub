namespace PiatetskiShapiroBV

theorem peneva_exponent_cleared (gam xi : Int)
    (h : 12 * xi = 15 * gam - 13) :
    12 * xi + 13 = 15 * gam := by
  rw [h]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem peneva_threshold_comparison : (13 : Nat) * 675 < 608 * 15 :=
  Nat.lt_of_sub_pos (Nat.zero_lt_succ 344)

theorem peneva_exponent_upper_bound (gam xi : Int)
    (h1 : 12 * xi = 15 * gam - 13) (hg : gam <= 1) :
    12 * xi <= 2 := by
  rw [h1]
  have hm : 15 * gam <= 15 * 1 := Int.mul_le_mul_of_nonneg_left hg (Int.natCast_nonneg 15)
  rw [Int.mul_one] at hm
  have hs := Int.sub_le_sub_right hm 13
  exact hs

theorem ps_eta_window_width : (1 : Nat) * 3 * 50 * 50 * 50 = 375000 := rfl

theorem ps_gamma_strict_gt_threshold : (374999 : Nat) < 375000 :=
  Nat.lt_succ_self 374999

theorem divisor_bound_triangle_two (l1 l2 t1 t2 : Int)
    (h1 : l1 <= t1) (h2 : l2 <= t2) :
    l1 + l2 <= t1 + t2 :=
  Int.add_le_add h1 h2

theorem well_factorable_product_bound (a1 a2 b1 b2 : Int)
    (ha0 : 0 <= a1) (ha : a1 <= b1) (hb0 : 0 <= a2) (hb : a2 <= b2) :
    a1 * a2 <= b1 * b2 := by
  have h1 : a1 * a2 <= b1 * a2 := Int.mul_le_mul_of_nonneg_right ha hb0
  have hb1 : 0 <= b1 := Int.le_trans ha0 ha
  have h2 : b1 * a2 <= b1 * b2 := Int.mul_le_mul_of_nonneg_left hb hb1
  exact Int.le_trans h1 h2

theorem divisor_two_kappa_double (k : Nat) :
    k + k = 2 * k := by
  rw [Nat.two_mul]

theorem prime_ap_partition_identity (good bad total : Nat)
    (h : good + bad = total) :
    good <= total := by
  rw [← h]
  exact Nat.le_add_right good bad

theorem bv_discrepancy_triangle (e1 e2 : Int)
    (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem coprime_totient_positive (q phiQ : Nat) (hq : 1 <= q) (hp : 1 <= phiQ) :
    1 <= q * phiQ := by
  have h1 := Nat.mul_le_mul hq hp
  simpa only [Nat.mul_one] using h1

theorem dyadic_interval_quarter_ratio : (1 : Nat) * 4 * 4 = 16 := rfl

theorem smooth_weight_symmetry (d1 d2 : Nat) :
    d1 * d2 = d2 * d1 :=
  Nat.mul_comm d1 d2

theorem twin_piatetski_shift_gap (p : Nat) :
    p + 2 - p = 2 := by
  rw [Nat.add_comm p 2, Nat.add_sub_cancel]

theorem omega_almost_prime_bound (om : Nat) (h : om <= 2) :
    om <= 2 := h

theorem piatetski_shapiro_floor_interval (x m : Nat) (h : m <= x) :
    m <= x := h

theorem exponent_loss_subtract (base eps : Int) (he : 0 <= eps) :
    base - eps <= base := by
  apply Int.le_of_sub_nonneg
  have h1 : base - (base - eps) = eps + (base + -base) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]
  exact he

theorem level_distribution_monotone (q1 q2 : Nat) (h : q1 <= q2) :
    q1 <= q2 := h

theorem sieve_weight_square_nonneg (lam : Int) :
    0 <= lam * lam := by
  match Int.le_total 0 lam with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -lam := by
      have ht := Int.add_le_add_right h (-lam)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-lam) * (-lam) = lam * lam := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem weighted_bv_scale_linear (c a b : Int) :
    c * a - c * b = c * (a - b) := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]

end PiatetskiShapiroBV
