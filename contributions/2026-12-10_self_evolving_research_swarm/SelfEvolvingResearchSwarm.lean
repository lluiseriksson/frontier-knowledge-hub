namespace SelfEvolvingResearchSwarm

theorem session_cost_nonneg (ntr ctr nev cev : Int)
    (h1 : 0 <= ntr) (h2 : 0 <= ctr) (h3 : 0 <= nev) (h4 : 0 <= cev) :
    0 <= ntr * ctr + nev * cev :=
  Int.add_nonneg (Int.mul_nonneg h1 h2) (Int.mul_nonneg h3 h4)

theorem potential_accum_monotone (p c : Int) (hc : 0 <= c) :
    p <= p + c :=
  Int.le_add_of_nonneg_right hc

theorem budget_available_complement (beta lock avail : Int)
    (h : avail = beta - lock) (hle : lock <= beta) :
    0 <= avail := by
  rw [h]
  exact Int.sub_nonneg_of_le hle

theorem available_plus_locked (beta lock : Int) :
    (beta - lock) + lock = beta :=
  Int.sub_add_cancel beta lock

theorem inheritance_conservation (i1 i2 dq : Int) (h : i1 + i2 = dq) :
    i1 <= dq -> i2 = dq - i1 := by
  intro _hle
  rw [← h, Int.add_comm i1 i2, Int.add_sub_cancel]

theorem improvement_strict_gap (m_new m_best eps : Int)
    (h : eps < m_new - m_best) :
    0 < (m_new - m_best) - eps :=
  Int.sub_pos_of_lt h

theorem delta_star_nonneg (m0 mv : Int) (h : m0 <= mv) :
    0 <= mv - m0 :=
  Int.sub_nonneg_of_le h

theorem step_count_stopping (s tp : Nat) (h : tp <= s) :
    0 <= s - tp := by
  have _h := h
  exact Nat.zero_le (s - tp)

theorem best_pool_reward_nonneg (gam p : Int) (hg : 0 <= gam) (hp : 0 <= p) :
    0 <= gam * p :=
  Int.mul_nonneg hg hp

theorem lineage_depth_bound (d lmax : Nat) (h : d <= lmax) :
    d <= lmax + 1 :=
  Nat.le_trans h (Nat.le_succ lmax)

theorem trial_eval_sum_swap (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem trial_cost_gap (ctr cev : Int) (h : ctr <= cev) :
    0 <= cev - ctr :=
  Int.sub_nonneg_of_le h

theorem commitment_projection_upper (rem c dq : Int)
    (hc : 0 <= c) (hd : 0 <= dq) :
    rem <= rem + (c + dq) :=
  Int.le_add_of_nonneg_right (Int.add_nonneg hc hd)

theorem admissible_subset_size (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem swarm_agent_count_pos (m : Nat) :
    0 < m + 1 :=
  Nat.succ_pos m

theorem reward_scale_monotone (d a1 a2 : Int)
    (hd : 0 <= d) (ha : a1 <= a2) :
    d * a1 <= d * a2 :=
  Int.mul_le_mul_of_nonneg_left ha hd

theorem environment_step_succ (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem eval_vs_trial_increment (p ctr cev : Int) (h : ctr <= cev) :
    p + ctr <= p + cev :=
  Int.add_le_add_left h p

theorem delta_telescope_step (m0 m1 m2 : Int) :
    (m2 - m1) + (m1 - m0) = m2 - m0 := by
  have hm1 : m1 + -m1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-m1) m1 (-m0), Int.add_comm (-m1) m1, hm1, Int.zero_add]

theorem positive_eps_threshold (e : Int) (he : 0 < e) :
    1 <= e + 1 :=
  Int.le_add_of_nonneg_left (Int.le_of_lt he)

end SelfEvolvingResearchSwarm
