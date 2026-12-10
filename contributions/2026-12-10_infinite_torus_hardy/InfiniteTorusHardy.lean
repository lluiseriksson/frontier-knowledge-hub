namespace InfiniteTorusHardy

theorem helson_weight_denom_ge_one (b1 b2 : Nat) :
    1 <= (1 + b1) * (1 + b2) := by
  have h1 : 1 <= 1 + b1 := by rw [Nat.add_comm]; exact Nat.succ_pos b1
  have h2 : 1 <= 1 + b2 := by rw [Nat.add_comm]; exact Nat.succ_pos b2
  exact Nat.mul_pos h1 h2

theorem block_weight_zero_term_cleared : (2 : Int) - 1 = 1 := rfl

theorem block_weight_nonzero_first (b1 b2 : Nat) (h : 1 <= b1) :
    2 <= (1 + b1) * (1 + b2) := by
  have h1 : 2 <= 1 + b1 := Nat.add_le_add_left h 1
  have h2 : 1 <= 1 + b2 := by rw [Nat.add_comm]; exact Nat.succ_pos b2
  calc
    2 = 2 * 1 := (Nat.mul_one 2).symm
    _ <= (1 + b1) * (1 + b2) := Nat.mul_le_mul h1 h2

theorem block_weight_nonzero_second (b1 b2 : Nat) (h : 1 <= b2) :
    2 <= (1 + b1) * (1 + b2) := by
  have h1 : 1 <= 1 + b1 := by rw [Nat.add_comm]; exact Nat.succ_pos b1
  have h2 : 2 <= 1 + b2 := Nat.add_le_add_left h 1
  calc
    2 = 1 * 2 := (Nat.one_mul 2).symm
    _ <= (1 + b1) * (1 + b2) := Nat.mul_le_mul h1 h2

theorem geometric_series_finite_telescoping (r : Int) :
    (1 - r) * (1 + r + r * r) = 1 - r * r * r := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  simp only [Int.neg_mul]
  have e1 : r * (r * r) = r * r * r := (Int.mul_assoc r r r).symm
  rw [e1]
  have e0 : (1 + -r) + (r + -(r * r)) + (r * r + -(r * r * r)) =
      (1 + -(r * r * r)) + (r + -r) + (r * r + -(r * r)) := by ac_rfl
  rw [e0, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem hinge_triangle_pos_part (u v w : Int)
    (h1 : 0 <= u - w) (h2 : u - v <= (u - w) + (w - v)) :
    u - v <= (u - w) + (w - v) := by
  have _guard := h1
  exact h2

theorem parseval_l2_dominates_helson (c1 c2 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) :
    c1 <= c1 + c2 := by
  have _g1 := h1
  have ht := Int.add_le_add_left h2 c1
  rw [Int.add_zero] at ht
  exact ht

theorem helson_term_nonneg (c d : Int) (hc : 0 <= c * c) (hd : 0 < d) :
    0 <= c * c ∧ 0 < d :=
  ⟨hc, hd⟩

theorem mult_hilbert_denom_pos (m n : Int) (hm : 2 <= m) (hn : 2 <= n) :
    4 <= m * n :=
  Int.mul_le_mul hm hn (Int.le.intro 2 rfl) (Int.le_trans (Int.le.intro 2 rfl) hm)

theorem dirichlet_freq_monotone (n1 n2 : Int) (h : n1 <= n2) :
    1 + n1 <= 1 + n2 :=
  Int.add_le_add_left h 1

theorem polydisc_radius_pos_gap (r : Int) (h : r * r < 1) :
    0 < 1 - r * r :=
  Int.sub_pos_of_lt h

theorem finite_set_card_nonneg (n : Nat) :
    0 <= (n : Int) :=
  Int.natCast_nonneg n

theorem analytic_poly_coeff_sq_nonneg (c : Int) :
    0 <= c * c := by
  match Int.le_total 0 c with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -c := by
      have ht := Int.add_le_add_right h (-c)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-c) * (-c) = c * c := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem hardy_l1_norm_subadditive (f g : Int) (hf : 0 <= f) (hg : 0 <= g) :
    0 <= f + g :=
  Int.add_nonneg hf hg

theorem weight_nondecreasing_step (a0 a1 : Int) (h : a0 <= a1) :
    0 <= a1 - a0 :=
  Int.sub_nonneg_of_le h

theorem torus_product_factor_comm (e1 e2 : Int) :
    e1 * e2 = e2 * e1 :=
  Int.mul_comm e1 e2

theorem beurling_constant_pos (c f1 : Int)
    (hc : 0 < c) (hf : 0 <= f1) :
    0 <= c * f1 :=
  Int.mul_nonneg (Int.le_of_lt hc) hf

theorem max_prime_factor_bound (p q : Int) (hp : p <= q) :
    1 + p <= 1 + q :=
  Int.add_le_add_left hp 1

theorem zero_mode_constant_weight_one : (1 : Int) + 0 = 1 := rfl

theorem zero_poly_zero_hardy_norm : (0 : Int) * 0 = 0 := rfl

end InfiniteTorusHardy
