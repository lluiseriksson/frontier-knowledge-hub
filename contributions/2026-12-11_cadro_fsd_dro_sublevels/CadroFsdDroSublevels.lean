namespace CadroFsdDroSublevels

theorem sublevel_telescope_three (r1 r2 r3 : Nat) (h1 : r1 <= r2) (h2 : r2 <= r3) :
    r3 - ((r3 - r2) + (r2 - r1)) = r1 := by
  have hsum : (r3 - r2) + (r2 - r1) = r3 - r1 := by
    apply Nat.add_right_cancel (m := r1)
    have h13 : r1 <= r3 := Nat.le_trans h1 h2
    rw [Nat.sub_add_cancel h13]
    calc (r3 - r2) + (r2 - r1) + r1
        = (r3 - r2) + ((r2 - r1) + r1) := Nat.add_assoc _ _ _
      _ = (r3 - r2) + r2 := by rw [Nat.sub_add_cancel h1]
      _ = r3 := Nat.sub_add_cancel h2
  rw [hsum, Nat.sub_sub_self (Nat.le_trans h1 h2)]

theorem ks_weights_telescope (q0 q1 q2 q3 : Nat)
    (h0 : q0 = 0) (h1 : q0 <= q1) (h2 : q1 <= q2) (h3 : q2 <= q3) :
    (q1 - q0) + (q2 - q1) + (q3 - q2) = q3 := by
  subst h0
  rw [Nat.sub_zero, Nat.add_assoc]
  have ha : (q2 - q1) + (q3 - q2) = q3 - q1 := by
    apply Nat.add_right_cancel (m := q1)
    rw [Nat.sub_add_cancel (Nat.le_trans h2 h3)]
    calc (q2 - q1) + (q3 - q2) + q1
        = (q3 - q2) + ((q2 - q1) + q1) := by ac_rfl
      _ = (q3 - q2) + q2 := by rw [Nat.sub_add_cancel h2]
      _ = q3 := Nat.sub_add_cancel h3
  rw [ha, Nat.add_sub_of_le (Nat.le_trans h2 h3)]

theorem fsd_expectation_monotone {w1 w2 s1 s2 : Nat} (h1 : s1 <= s2) :
    w1 * s1 + w2 * s1 <= w1 * s1 + w2 * s2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left w2 h1) (w1 * s1)

theorem ambiguity_coverage_complement (beta den : Nat) (h : beta <= den) :
    den - beta + beta = den :=
  Nat.sub_add_cancel h

theorem saa_bounded_by_dro (v_saa v_dro : Nat) (_h : v_saa <= v_dro) :
    0 <= v_dro - v_saa :=
  Nat.zero_le _

theorem nested_sublevels_cardinality {c1 c2 : Nat} (h : c1 <= c2) :
    c1 <= c2 :=
  h

theorem worst_case_loss_nonneg (w s : Nat) :
    0 <= w * s :=
  Nat.zero_le _

theorem ks_band_shift_monotone (i n gam : Nat) (_h : gam <= i) :
    i - gam <= n + i :=
  Nat.le_trans (Nat.sub_le i gam) (Nat.le_add_left i n)

theorem empirical_cdf_step (k n : Nat) (h : k <= n) :
    k <= n :=
  h

theorem dual_epigraph_weak_duality (primal dual : Int) (h : primal <= dual) :
    0 <= dual - primal :=
  Int.sub_nonneg.mpr h

theorem affine_cost_envelope_max (a b : Nat) :
    a <= Nat.max a b ∧ b <= Nat.max a b :=
  ⟨Nat.le_max_left a b, Nat.le_max_right a b⟩

theorem weight_simplex_entry_nonneg (q1 q2 : Nat) (_h : q1 <= q2) :
    0 <= q2 - q1 :=
  Nat.zero_le _

theorem sublevel_reference_gap (r_top r_i : Nat) (h : r_i <= r_top) :
    r_i <= r_top :=
  h

theorem calibration_sample_positive (n : Nat) (hn : 1 <= n) :
    0 < n :=
  hn

theorem dominance_shift_add (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem quantile_threshold_order {q1 q2 q3 : Nat} (h1 : q1 <= q2) (h2 : q2 <= q3) :
    q1 <= q3 :=
  Nat.le_trans h1 h2

theorem dual_multiplier_nonneg (lam : Nat) :
    0 <= lam :=
  Nat.zero_le lam

theorem epigraph_weight_product_comm (w s : Nat) :
    w * s = s * w :=
  Nat.mul_comm w s

theorem out_of_sample_bound_transitive {v_true v_hat v_cert : Nat}
    (h1 : v_true <= v_hat) (h2 : v_hat <= v_cert) :
    v_true <= v_cert :=
  Nat.le_trans h1 h2

theorem linear_combination_add_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

end CadroFsdDroSublevels
