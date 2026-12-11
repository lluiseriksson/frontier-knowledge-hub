namespace GlmMleLinearClassification

theorem lp_bounds_ordered (l_a u_a : Int) (h : l_a <= u_a) :
    0 <= u_a - l_a :=
  Int.sub_nonneg.mpr h

theorem finite_mle_collapse (l_a u_a : Int) (h1 : l_a = 0) (h2 : u_a = 0) :
    u_a - l_a = 0 := by
  subst h1; subst h2; decide

theorem positive_divergence_gap (l_a u_a : Int) (h1 : l_a = 0) (h2 : 0 < u_a) :
    0 < u_a - l_a := by
  subst h1; simpa using h2

theorem negative_divergence_gap (l_a u_a : Int) (h1 : l_a < 0) (h2 : u_a = 0) :
    l_a < u_a := by
  subst h2; exact h1

theorem indeterminate_spans_zero (l_a u_a : Int) (h1 : l_a < 0) (h2 : 0 < u_a) :
    l_a < u_a :=
  Int.lt_trans h1 h2

theorem box_constraint_zero_in_feasible (lo hi : Int) (h1 : lo <= 0) (h2 : 0 <= hi) :
    lo <= hi :=
  Int.le_trans h1 h2

theorem konis_sum_ge_k_min (r1 r2 r3 r4 t : Int)
    (h1 : t <= r1) (h2 : t <= r2) (h3 : t <= r3) (h4 : t <= r4) :
    4 * t <= r1 + r2 + r3 + r4 := by
  have h12 := Int.add_le_add h1 h2
  have h34 := Int.add_le_add h3 h4
  have hsum := Int.add_le_add h12 h34
  have h4t : 4 * t = (t + t) + (t + t) := by
    calc 4 * t = (2 + 2) * t := rfl
      _ = 2 * t + 2 * t := Int.add_mul 2 2 t
      _ = (t + t) + (t + t) := by rw [Int.two_mul]
  calc 4 * t = (t + t) + (t + t) := h4t
    _ <= (r1 + r2) + (r3 + r4) := hsum
    _ = r1 + r2 + r3 + r4 := by ac_rfl

theorem box_negation_symmetry (d : Int) (h1 : -1 <= d) (h2 : d <= 1) :
    -1 <= -d ∧ -d <= 1 := by
  have hi : -d <= -(-1) := Int.neg_le_neg h1
  have h11 : -(-1 : Int) = 1 := by decide
  rw [h11] at hi
  exact ⟨Int.neg_le_neg h2, hi⟩

theorem full_rank_dim_bound (p n : Nat) (h : p <= n) :
    p <= n :=
  h

theorem separation_witness_exists (n_finite p_params : Nat) (h : n_finite < p_params) :
    0 < p_params - n_finite :=
  Nat.sub_pos_of_lt h

theorem likelihood_supremum_le_profile (l_val l_sup : Int) (h : l_val <= l_sup) :
    l_val <= l_sup :=
  h

theorem inverse_link_strict_monotone (g1 g2 : Int) (h : g1 < g2) :
    0 < g2 - g1 :=
  Int.sub_pos.mpr h

theorem multinomial_odds_positivity {r : Nat} (_hr : 0 < r) :
    0 < r + 1 :=
  Nat.succ_pos r

theorem poisson_multinomial_sum_partition (n1 n2 ntot : Nat) (h : ntot = n1 + n2) :
    n1 <= ntot ∧ n2 <= ntot :=
  ⟨by subst h; exact Nat.le_add_right n1 n2, by subst h; exact Nat.le_add_left n2 n1⟩

theorem profile_flatness_upper (l_t l_sup : Int) (h : l_t = l_sup) :
    l_sup <= l_t :=
  Int.le_of_eq h.symm

theorem cone_nonneg_scaling {c x : Nat} (_hc : 0 <= c) :
    0 <= c * x :=
  Nat.zero_le _

theorem loglik_weight_positivity {w1 w2 : Nat} (h1 : 0 < w1) (_h2 : 0 < w2) :
    0 < w1 + w2 :=
  Nat.lt_of_lt_of_le h1 (Nat.le_add_right w1 w2)

theorem basis_vector_coordinate_recovery (a_j : Int) :
    1 * a_j = a_j :=
  Int.one_mul a_j

theorem lp_duality_weak_bound (primal dual : Int) (h : primal <= dual) :
    0 <= dual - primal :=
  Int.sub_nonneg.mpr h

theorem mle_linear_combo_add (a b x : Int) :
    (a + b) * x = a * x + b * x :=
  Int.add_mul a b x

end GlmMleLinearClassification
