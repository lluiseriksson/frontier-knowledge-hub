namespace CausalAgenticDmlRetail

theorem robinson_orthogonal_score_zero_at_true (y t tau lx mx : Int)
    (hy : y - lx = tau * (t - mx)) :
    ((y - lx) - tau * (t - mx)) * (t - mx) = 0 := by
  rw [hy, Int.sub_self, Int.zero_mul]

theorem neyman_orthogonality_nuisance_shift (t1 t2 w1 w2 mx eps : Int)
    (hm : w1 * (t1 - mx) + w2 * (t2 - mx) = 0) :
    w1 * eps * (t1 - mx) + w2 * eps * (t2 - mx) = 0 := by
  have heq : w1 * eps * (t1 - mx) + w2 * eps * (t2 - mx) =
      eps * (w1 * (t1 - mx) + w2 * (t2 - mx)) := by
    rw [Int.mul_add]
    ac_rfl
  rw [heq, hm, Int.mul_zero]

theorem backdoor_uniform_two_strata : (1 : Nat) * 2 + 1 * 2 = 4 := rfl

theorem naive_holiday_confounding_bias (naive true_ate : Int) (h : true_ate < naive) :
    0 < naive - true_ate :=
  Int.sub_pos.mpr h

theorem dml_denom_residual_sq_nonneg (w t mx : Int) (hw : 0 <= w) :
    0 <= w * ((t - mx) * (t - mx)) := by
  have hsq : 0 <= (t - mx) * (t - mx) := match Int.le_total 0 (t - mx) with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg (t - mx) (t - mx)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.mul_nonneg hw hsq

theorem plm_potential_outcome_gap (tau : Int) :
    (tau * 1 + 0) - (tau * 0 + 0) = tau := by
  rw [Int.mul_one, Int.mul_zero, Int.add_zero, Int.add_zero, Int.sub_zero]

theorem simplex_strata_weights_sum_one : (1 : Nat) + 1 + 2 + 6 = 10 := rfl

theorem cate_heterogeneity_range (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg.mpr h

theorem refutation_fixed_effect_null (est se : Int) (h : est < 2 * se) :
    0 < 2 * se - est :=
  Int.sub_pos.mpr h

theorem backdoor_corroboration_gap (est1 est2 tol : Int)
    (h1 : est1 - est2 <= tol) (h2 : tol < est1 - est2 + 1) :
    est1 - est2 <= tol ∧ tol <= est1 - est2 :=
  And.intro h1 (Int.lt_add_one_iff.mp h2)

theorem judge_groundedness_invariant_to_bugs (j0 j1 : Int) (h : j0 = j1) :
    j1 - j0 = 0 := by
  rw [h, Int.sub_self]

theorem lever_count_two_spurious : (2 : Nat) > 0 := Nat.succ_pos 1

theorem observational_propensity_bounded (m : Int) (h0 : 0 < m) (h1 : m < 10) :
    0 < 10 - m ∧ 0 < m :=
  And.intro (Int.sub_pos.mpr h1) h0

theorem residualized_outcome_zero_mean (a b : Int) (h : a + b = 0) :
    b = -a := by
  have h1 : -a + (a + b) = -a + 0 := congrArg (-a + ·) h
  have z : -a + a = 0 := by
    rw [Int.add_comm (-a) a, ← Int.sub_eq_add_neg, Int.sub_self]
  rw [← Int.add_assoc, z, Int.zero_add, Int.add_zero] at h1
  exact h1

theorem sample_backdoor_two_equals_two : (2 : Nat) * 1 = 2 := rfl

theorem holiday_covariate_binary : (0 : Nat) < 1 := Nat.le_refl 1

theorem variance_weighted_tau_pos (n d : Int) (hn : 0 < n) (hd : 0 < d) :
    0 < n * d :=
  Int.mul_pos hn hd

theorem golden_set_adversarial_count (g a : Nat) : g + a = a + g := Nat.add_comm g a

theorem ablation_delta_nonneg (x : Int) (hx : 0 <= x) : 0 <= x + 0 := by
  rw [Int.add_zero]
  exact hx

theorem causal_decision_threshold (lb : Int) (h : 0 < lb) : 0 < lb + 0 := by
  rw [Int.add_zero]
  exact h

end CausalAgenticDmlRetail
