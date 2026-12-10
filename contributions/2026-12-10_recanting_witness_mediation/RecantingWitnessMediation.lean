namespace RecantingWitnessMediation

theorem mediation_telescoping_decomposition (e4 e3 e2 e1 e0 : Int) :
    (e4 - e3) + (e3 - e2) + (e2 - e1) + (e1 - e0) = e4 - e0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z3 : -e3 + e3 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : -e2 + e2 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have z1 : -e1 + e1 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har :
      (e4 + -e3) + (e3 + -e2) + (e2 + -e1) + (e1 + -e0) =
      e4 + (-e3 + e3) + (-e2 + e2) + (-e1 + e1) + -e0 := by ac_rfl
  rw [har, z3, z2, z1, Int.add_zero, Int.add_zero, Int.add_zero]

theorem frechet_hoeffding_coupling_upper (g p0 p1 : Int)
    (h0 : g <= p0) (h1 : g <= p1) :
    2 * g <= p0 + p1 := by
  rw [Int.two_mul]
  exact Int.add_le_add h0 h1

theorem frechet_hoeffding_coupling_lower (g p0 p1 rem : Int)
    (hm0 : g + rem <= 1) (hp : p0 + p1 <= 1 + g + rem) :
    0 <= rem -> (p0 + p1 - 1 <= g + rem) := by
  intro _
  have _hm0 := hm0
  have h1 := Int.sub_le_sub_right hp 1
  rw [Int.add_assoc 1 g rem, Int.add_comm 1 (g + rem), Int.add_sub_cancel] at h1
  exact h1

theorem npsem_coupling_marginal_one (g01 g11 p1 : Int)
    (h : g01 + g11 = p1) (hg : 0 <= g01) :
    g11 <= p1 := by
  have h1 : g11 <= g01 + g11 := Int.le_add_of_nonneg_left hg
  rw [h] at h1
  exact h1

theorem entropic_ot_regularization_gap (opt reg eps : Int)
    (h : reg <= opt + eps) :
    reg - opt <= eps := by
  have h1 := Int.sub_le_sub_right h opt
  rw [Int.add_comm opt eps, Int.add_sub_cancel] at h1
  exact h1

theorem bernoulli_complement_sum_one (p : Int) :
    p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm 1 (-p)]
  have har : p + (-p + 1) = (p + -p) + 1 := (Int.add_assoc p (-p) 1).symm
  have zp : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zp, Int.zero_add]

theorem sharp_bound_interval_width (ub lb : Int) (h : lb <= ub) :
    0 <= ub - lb :=
  Int.sub_nonneg_of_le h

theorem recanting_witness_confound_count : (1 : Nat) + 1 = 2 := rfl

theorem cross_world_independence_weight (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 * p2 :=
  Int.mul_nonneg h1 h2

theorem sensitivity_model_improves_bound (w_tight w_raw : Int) (h : w_tight <= w_raw) :
    0 <= w_raw - w_tight :=
  Int.sub_nonneg_of_le h

theorem total_effect_sign_preserve (t : Int) (ht : 0 < t) :
    0 < t * 1 := by
  rw [Int.mul_one]
  exact ht

theorem mediator_outcome_level_count (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem separable_treatment_components : (1 : Nat) + 1 = 2 := rfl

theorem nonparametric_efficiency_var_nonneg (s : Int) :
    0 <= s * s := by
  match Int.le_total 0 s with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem pathway_index_advance (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem covariate_stratum_comm (w1 w2 : Nat) :
    w1 + w2 = w2 + w1 :=
  Nat.add_comm w1 w2

theorem estimator_bias_cancel (b : Int) :
    b - b = 0 :=
  Int.sub_self b

theorem identification_margin_shift (a d : Int) :
    (a + d) - d = a :=
  Int.add_sub_cancel a d

theorem randomized_analogue_gap_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem sample_splitting_folds (n1 n2 : Nat) (h : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

end RecantingWitnessMediation
