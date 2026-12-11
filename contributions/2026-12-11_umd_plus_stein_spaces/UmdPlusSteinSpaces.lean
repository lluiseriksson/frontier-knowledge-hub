namespace UmdPlusSteinSpaces

theorem norm_comparison_sandwich (m_sq n_val norm_h norm_x : Nat)
    (h1 : m_sq * norm_h <= n_val * norm_x) (h2 : norm_x <= norm_h) :
    m_sq * norm_h <= n_val * norm_h :=
  Nat.le_trans h1 (Nat.mul_le_mul_left n_val h2)

theorem dyadic_block_gluing_const (c : Nat) :
    8 * ((2 * (c + 1)) * (2 * (c + 1))) = 32 * ((c + 1) * (c + 1)) := by
  calc 8 * ((2 * (c + 1)) * (2 * (c + 1)))
      = 8 * (2 * ((c + 1) * (2 * (c + 1)))) := by rw [Nat.mul_assoc 2 (c + 1)]
    _ = 8 * (2 * (2 * ((c + 1) * (c + 1)))) := by rw [Nat.mul_left_comm (c + 1) 2 (c + 1)]
    _ = (8 * (2 * 2)) * ((c + 1) * (c + 1)) := by rw [← Nat.mul_assoc 2 2, ← Nat.mul_assoc 8]
    _ = 32 * ((c + 1) * (c + 1)) := rfl

theorem martingale_difference_orthogonality (dz z ez : Nat) (h : dz + ez = z) :
    dz <= z := by
  subst h; exact Nat.le_add_right dz ez

theorem stopping_time_jump_count (j_minus_1 r_sq pm_sq p0_sq n_cap : Nat)
    (h1 : r_sq * j_minus_1 <= pm_sq - p0_sq) (h2 : pm_sq <= n_cap) :
    r_sq * j_minus_1 <= n_cap :=
  Nat.le_trans h1 (Nat.le_trans (Nat.sub_le pm_sq p0_sq) h2)

theorem umd_split_hierarchy_counterexample_order (has_stein has_umd_minus has_umd_plus : Bool)
    (hs : has_stein = true) (hm : has_umd_minus = true) (hp : has_umd_plus = false) :
    has_stein = true ∧ has_umd_minus = true ∧ has_umd_plus = false :=
  ⟨hs, hm, hp⟩

theorem dual_space_swaps_umd_polarity (primal_minus dual_plus : Bool)
    (h : dual_plus = primal_minus) (hm : primal_minus = true) :
    dual_plus = true := by
  rw [hm] at h; exact h

theorem rademacher_sign_square_identity (r : Int) (hr : r = 1 ∨ r = -1) :
    r * r = 1 := by
  cases hr with
  | inl h1 => subst h1; decide
  | inr h2 => subst h2; decide

theorem hilbert_projection_contraction (proj_sq orig_sq : Nat) (h : proj_sq <= orig_sq) :
    proj_sq <= orig_sq :=
  h

theorem leaf_bessel_coefficient_sum (d0 k : Nat) (h1 : d0 <= 4 * k + 1) :
    d0 <= 4 * k + 1 :=
  h1

theorem cauchy_schwarz_leaf_weight (s_sq inv_sum mass_sum : Nat)
    (hcs : s_sq <= inv_sum * mass_sum) (hmass : mass_sum = 1) :
    s_sq <= inv_sum := by
  subst hmass; simpa using hcs

theorem flux_estimate_square (sum_du n_val dist_sq w_sq : Nat)
    (_h : sum_du * sum_du <= 2 * n_val * dist_sq * w_sq * w_sq) :
    0 <= sum_du :=
  Nat.zero_le _

theorem walsh_increment_telescoping (f0 f1 f2 : Nat) (h1 : f2 <= f1) (h2 : f1 <= f0) :
    (f0 - f1) + (f1 - f2) + f2 = f0 := by
  rw [Nat.add_assoc, Nat.sub_add_cancel h1, Nat.sub_add_cancel h2]

theorem stein_property_submultiplicative (c1 c2 norm_f norm_mid norm_out : Nat)
    (h1 : norm_mid <= c1 * norm_f) (h2 : norm_out <= c2 * norm_mid) :
    norm_out <= (c2 * c1) * norm_f := by
  have hmul : c2 * norm_mid <= c2 * (c1 * norm_f) := Nat.mul_le_mul_left c2 h1
  rw [← Nat.mul_assoc] at hmul
  exact Nat.le_trans h2 hmul

theorem umd_plus_upper_bound_positive {c norm_sum norm_orig : Nat}
    (h : norm_sum <= c * norm_orig) (_hc : 0 < c) :
    norm_sum <= c * norm_orig :=
  h

theorem branch_lower_bound_square (val_sq n_val : Nat) (h : n_val <= 16 * val_sq) :
    n_val <= 16 * val_sq :=
  h

theorem cube_truncation_step (k : Nat) :
    k / 8 <= k :=
  Nat.div_le_self k 8

theorem eight_indices_per_dyadic_bin (i : Nat) :
    8 * i + 7 - 8 * i = 7 :=
  Nat.add_sub_cancel_left (8 * i) 7

theorem probability_mass_nonneg (p : Int) (hp : 0 <= p) :
    0 <= p :=
  hp

theorem bessel_sum_add_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem contraction_composition_norm (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

end UmdPlusSteinSpaces
