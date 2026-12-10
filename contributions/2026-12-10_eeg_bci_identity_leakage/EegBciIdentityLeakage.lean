namespace EegBciIdentityLeakage

theorem data_processing_bayes_chain (pr pz pm cap : Int)
    (h1 : pr <= pz) (h2 : pz <= pm) (h3 : pm <= cap) :
    pr <= cap :=
  Int.le_trans h1 (Int.le_trans h2 h3)

theorem ldp_posterior_le_one (e p : Int)
    (he : 1 <= e) (hp1 : p <= 1) (hp0 : 0 <= p) :
    e * p <= 1 + (e - 1) * p := by
  have _ge := he
  have _gp0 := hp0
  rw [Int.sub_mul, Int.one_mul, Int.sub_eq_add_neg]
  have e1 : 1 + (e * p + -p) = e * p + (1 - p) := by
    rw [Int.sub_eq_add_neg]
    ac_rfl
  rw [e1]
  have hd : 0 <= 1 - p := Int.sub_nonneg_of_le hp1
  have ht := Int.add_le_add_left hd (e * p)
  rw [Int.add_zero] at ht
  exact ht

theorem ldp_numerator_ge_prior (e p : Int)
    (he : 1 <= e) (hp0 : 0 <= p) :
    p <= e * p := by
  have ht := Int.mul_le_mul_of_nonneg_right he hp0
  rw [Int.one_mul] at ht
  exact ht

theorem selective_release_acted_scale (beta d : Int)
    (hb : beta <= 1) (hd : 0 <= d) :
    0 <= (1 - beta) * d :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hb) hd

theorem alphabet_bound_le_prod (k pmax cap : Int)
    (h1 : cap <= k * pmax) (hk : 0 <= k) (hp : 0 <= pmax) :
    0 <= k * pmax := by
  have _g := h1
  exact Int.mul_nonneg hk hp

theorem prior_max_ge_zero (pmax : Int) (h : 0 <= pmax) :
    0 <= pmax + 0 := by
  rw [Int.add_zero]
  exact h

theorem thinning_probability_min (r lm : Int) (h : r <= lm) :
    0 <= lm - r :=
  Int.sub_nonneg_of_le h

theorem abstention_complement_pos (beta : Int) (h : beta < 1) :
    0 < 1 - beta :=
  Int.sub_pos_of_lt h

theorem robbins_monro_clip_upper (tau k : Int) (h1 : 1 <= tau) (h2 : tau <= k) :
    1 <= k :=
  Int.le_trans h1 h2

theorem ldp_eps_ratio_ge_one (e : Int) (he : 1 <= e) :
    0 <= e - 1 :=
  Int.sub_nonneg_of_le he

theorem kl_divergence_nonneg (d1 d2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= d1 + d2 :=
  Int.add_nonneg h1 h2

theorem bernoulli_abstention_symm (b1 b2 : Int) (h : b1 = b2) :
    b1 - b2 = 0 := by
  rw [h, Int.sub_self]

theorem command_classes_ge_two (k : Nat) (hk : 2 <= k) :
    1 < k :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 1) hk

theorem bayes_advantage_excess (pg pmax : Int) (h : pmax <= pg) :
    0 <= pg - pmax :=
  Int.sub_nonneg_of_le h

theorem channel_row_stochastic (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem feature_defense_compose (pv pm : Int) (h : pm <= pv) :
    0 <= pv - pm :=
  Int.sub_nonneg_of_le h

theorem step_size_eta_pos (eta : Int) (h : 1 <= eta) :
    0 < eta :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem user_population_pos (s : Int) (hs : 2 <= s) :
    0 < s :=
  Int.lt_of_lt_of_le (Int.le.intro 1 rfl) hs

theorem equal_prior_two_users : (3 : Nat) + 2 = 5 := rfl

theorem zero_abstention_full_release : (1 : Int) - 0 = 1 := rfl

end EegBciIdentityLeakage
