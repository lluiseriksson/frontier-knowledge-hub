namespace TrustGuardedForwarding

theorem adjacent_swap_work_diff (c1 c2 p1 p2 : Int) :
    (c2 + c1 * (1 - p2)) - (c1 + c2 * (1 - p1)) = c2 * p1 - c1 * p2 := by
  simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one, Int.neg_add, Int.neg_neg]
  have e : c2 + (c1 + -(c1 * p2)) + (-c1 + (-c2 + c2 * p1)) =
      (c2 * p1 + -(c1 * p2)) + (c1 + -c1) + (c2 + -c2) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem smith_ratio_optimality (pref c1 c2 p1 p2 : Int)
    (hpref : 0 <= pref) (hopt : c1 * p2 <= c2 * p1) :
    0 <= pref * (c2 * p1 - c1 * p2) :=
  Int.mul_nonneg hpref (Int.sub_nonneg_of_le hopt)

theorem equal_prob_cost_tiebreaker (p c1 c2 : Int)
    (hp : 0 <= p) (hc : c1 <= c2) :
    0 <= (c2 - c1) * p :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hc) hp

theorem equal_prob_equal_cost_zero_diff (p c : Int) :
    (c + c * (1 - p)) - (c + c * (1 - p)) = 0 :=
  Int.sub_self (c + c * (1 - p))

theorem survival_prob_factor_nonneg (p q : Int)
    (hp : p <= q) (hq : 0 <= q) :
    0 <= q - p := by
  have _guard := hq
  exact Int.sub_nonneg_of_le hp

theorem prefix_survival_prod_nonneg (s1 s2 : Int)
    (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 * s2 :=
  Int.mul_nonneg h1 h2

theorem amplification_ratio_cleared (fwd inj c b : Int)
    (hinj : 0 <= inj) (h : fwd <= c * b) :
    fwd <= c * b := by
  have _guard := hinj
  exact h

theorem cluster_forwarding_cap_monotone (c b1 b2 : Int)
    (hc : 0 <= c) (hb : b1 <= b2) :
    c * b1 <= c * b2 :=
  Int.mul_le_mul_of_nonneg_left hb hc

theorem chain_work_nonneg (w1 w2 : Int) (h1 : 0 <= w1) (h2 : 0 <= w2) :
    0 <= w1 + w2 :=
  Int.add_nonneg h1 h2

theorem early_drop_saves_cost (c s1 s2 : Int)
    (hc : 0 <= c) (hs : s1 <= s2) :
    c * s1 <= c * s2 :=
  Int.mul_le_mul_of_nonneg_left hs hc

theorem trust_score_bounded (t : Int) (h0 : 0 <= t) (h1 : t <= 1) :
    0 <= t ∧ t <= 1 :=
  ⟨h0, h1⟩

theorem neighbor_congestion_slack (cap occ : Int) (h : occ <= cap) :
    0 <= cap - occ :=
  Int.sub_nonneg_of_le h

theorem hop_ttl_decrement_nonneg (ttl : Int) (h : 1 <= ttl) :
    0 <= ttl - 1 :=
  Int.sub_nonneg_of_le h

theorem rate_limiter_budget_split (b1 b2 bTot : Int) (h : b1 + b2 = bTot) :
    bTot - b1 = b2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem rejection_prob_complement (p q : Int) (h : p + q = 1) :
    1 - p = q := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem packet_size_linearity (n1 n2 sz : Int) :
    (n1 + n2) * sz = n1 * sz + n2 * sz :=
  Int.add_mul n1 n2 sz

theorem guard_cost_pos (c : Int) (h : 0 < c) :
    0 <= c :=
  Int.le_of_lt h

theorem duplicate_suppression_reduces_load (fDup fDedup : Int) (h : fDedup <= fDup) :
    0 <= fDup - fDedup :=
  Int.sub_nonneg_of_le h

theorem multi_hop_amp_prod (c b mult : Int) (hc : 0 <= c) (hb : 0 <= b) (hm : 0 <= mult) :
    0 <= mult * (c * b) :=
  Int.mul_nonneg hm (Int.mul_nonneg hc hb)

theorem empty_mesh_zero_forwarded : (0 : Int) * 0 = 0 := rfl

end TrustGuardedForwarding
