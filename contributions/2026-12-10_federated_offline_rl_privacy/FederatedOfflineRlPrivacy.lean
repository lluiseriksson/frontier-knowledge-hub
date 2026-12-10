namespace FederatedOfflineRlPrivacy

theorem zcdp_horizon_composition (h rb rl : Int) (heq : rb = rl) :
    h * (rb + rl) = (2 * h) * rb := by
  rw [<- heq, <- Int.two_mul rb]
  ac_rfl

theorem clipping_budget_sq_identity (h nm ulam ub root : Int)
    (hr : root * root = nm * ulam) (hub : ub = (2 * h) * root) :
    ub * ub = (2 * h) * (2 * h) * (nm * ulam) := by
  rw [hub]
  have he : (2 * h) * root * ((2 * h) * root) = (2 * h) * (2 * h) * (root * root) := by ac_rfl
  rw [he, hr]

theorem concentrability_lower_one (c s b : Int) (hs : s <= c * b) (hcb : b <= s) (hb : 0 < b) :
    b <= c * b := by
  have _hb := hb
  exact Int.le_trans hcb (Int.le_trans hs (Int.le_refl (c * b)))

theorem condition_number_ge_one (lam1 lamr : Int) (h : lamr <= lam1) :
    0 <= lam1 - lamr :=
  Int.sub_nonneg_of_le h

theorem no_clipping_frobenius_slack (norm_f ub : Int) (h : norm_f <= ub) :
    0 <= ub - norm_f :=
  Int.sub_nonneg_of_le h

theorem effective_participation_pos (num den : Int) (hn : 0 < num) (hd : 0 < den) :
    0 < num * den :=
  Int.mul_pos hn hd

theorem privacy_split_symm (rb rl : Int) :
    rb + rl = rl + rb :=
  Int.add_comm rb rl

theorem two_feature_sign_cancel (s : Int) :
    s + (-s) = 0 :=
  Int.add_right_neg s

theorem minimax_risk_nonneg (vstar vhat : Int) (h : vhat <= vstar) :
    0 <= vstar - vhat :=
  Int.sub_nonneg_of_le h

theorem client_roster_total_samples (n1 n2 n3 : Int)
    (h1 : 0 <= n1) (h2 : 0 <= n2) (h3 : 0 <= n3) :
    0 <= n1 + n2 + n3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem noise_variance_monotone (r1 r2 s : Int) (hr : r1 <= r2) (hs : 0 <= s) :
    r1 * s <= r2 * s :=
  Int.mul_le_mul_of_nonneg_right hr hs

theorem rank_projector_bound (r d : Nat) (h : r <= d) :
    r <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem retained_spectrum_ordering (l1 l2 l3 : Int) (h1 : l3 <= l2) (h2 : l2 <= l1) :
    l3 <= l1 :=
  Int.le_trans h1 h2

theorem gaussian_channel_pairs_even (h : Nat) :
    2 * h = h + h :=
  Nat.two_mul h

theorem upper_bound_additive_split (e_priv e_stat e_tot : Int) (h : e_priv + e_stat <= e_tot) :
    0 <= e_tot - (e_priv + e_stat) :=
  Int.sub_nonneg_of_le h

theorem squared_budget_nonneg (u : Int) :
    0 <= u * u := by
  cases Int.le_total 0 u with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -u := Int.neg_nonneg_of_nonpos h
    have hm : (-u) * (-u) = u * u := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem snr_ratio_trans (a b c : Int) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Int.le_trans h1 h2

theorem homogeneous_client_scale (m n u : Int) :
    m * (n * u) = (m * n) * u :=
  (Int.mul_assoc m n u).symm

theorem lower_order_stat_gap (stat_term priv_term : Int) (h : stat_term <= priv_term) :
    stat_term + priv_term <= 2 * priv_term := by
  rw [Int.two_mul priv_term]
  exact Int.add_le_add_right h priv_term

theorem bellman_backup_horizon_pos (h : Nat) : 0 < h + 1 := Nat.zero_lt_succ h

end FederatedOfflineRlPrivacy
