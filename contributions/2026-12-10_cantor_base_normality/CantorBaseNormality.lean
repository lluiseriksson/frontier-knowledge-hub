namespace CantorBaseNormality

theorem base_val_superadditive_min_left (vx vy m : Int)
    (hm : m <= vx) :
    m + vy <= vx + vy :=
  Int.add_le_add_right hm vy

theorem base_val_superadditive_min_right (vx vy m : Int)
    (hm : m <= vy) :
    vx + m <= vx + vy :=
  Int.add_le_add_left hm vx

theorem p_adic_progression_lower (d n nuL : Int)
    (hd : 1 <= d) (hn : 0 <= n) :
    n - nuL <= d * n - nuL := by
  have h1 : 1 * n <= d * n := Int.mul_le_mul_of_nonneg_right hd hn
  rw [Int.one_mul] at h1
  exact Int.add_le_add_right h1 (-nuL)

theorem obedient_modulus_sq_b2 : (1 : Int) * 1 + 1 * 1 = 2 := rfl

theorem obedient_half_bound_cleared : 2 * ((1 : Int) * 1 + 1 * 1) = 4 := rfl

theorem submultiplicative_word_step (p1 p2 pSum : Int)
    (h1 : 0 <= p1) (h2 : 0 <= p2) (hle : pSum <= p1 * p2) :
    0 <= p1 * p2 - pSum := by
  have _g1 := h1
  have _g2 := h2
  exact Int.sub_nonneg_of_le hle

theorem fourier_product_decay_step (f1 f2 : Int)
    (h1 : 0 <= f1) (h1u : f1 <= 1) (h2 : 0 <= f2) (h2u : f2 <= 1) :
    f1 * f2 <= 1 := by
  have h12 := Int.mul_le_mul h1u h2u h2 (Int.le.intro 1 rfl)
  rw [Int.mul_one] at h12
  have _g1 := h1
  exact h12

theorem cantor_base_three_drop : (2 : Int) * 1 < 3 := Int.le.intro 0 rfl

theorem liouville_exponent_gap (n k : Int) (h : k <= n) :
    0 <= n - k :=
  Int.sub_nonneg_of_le h

theorem entropy_zero_sparse_count (c n : Int)
    (h1 : 0 <= c) (h2 : c <= n) :
    0 <= n - c := by
  have _g := h1
  exact Int.sub_nonneg_of_le h2

theorem mult_independent_coprime_gap (a b : Int) (h : 0 < a) (hb : a < b) :
    0 < b :=
  Int.lt_trans h hb

theorem rational_approx_denom_pos (q n : Int) (hq : 1 <= q) (hn : 0 <= n) :
    0 < q + n := by
  have ht := Int.add_le_add hq hn
  rw [Int.add_zero] at ht
  exact Int.lt_of_lt_of_le (Int.le.intro 0 rfl) ht

theorem prime_exponent_div_cleared (v e q r : Int) (h : v = e * q + r) :
    v - r = e * q := by
  rw [h, Int.add_sub_cancel]

theorem zero_remainder_exact_div (e q : Int) :
    e * q + 0 = e * q :=
  Int.add_zero (e * q)

theorem base_shift_add_one (v : Int) :
    v + 1 - 1 = v :=
  Int.add_sub_cancel v 1

theorem fourier_card_lower_bound (c1 c2 : Int) (h : c1 <= c2) :
    0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem normal_frequency_simplex (f0 f1 : Int) (h : f0 + f1 = 1) :
    1 - f0 = f1 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem discrepancy_sym_abs_sq (d : Int) :
    (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem sequence_sparsity_ratio (s1 s2 : Int)
    (h1 : 0 <= s1) (h2 : s1 < s2) :
    0 < s2 :=
  Int.lt_of_le_of_lt h1 h2

theorem unit_root_sum_trivial_zero : (1 : Int) + (-1) = 0 := rfl

end CantorBaseNormality
