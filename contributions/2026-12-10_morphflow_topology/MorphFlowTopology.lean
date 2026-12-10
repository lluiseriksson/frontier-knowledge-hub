namespace MorphFlowTopology

theorem dueling_mean_q_exact_cleared (v a1 a2 a3 : Int) :
    (3 * v + (3 * a1 - (a1 + a2 + a3))) +
    (3 * v + (3 * a2 - (a1 + a2 + a3))) +
    (3 * v + (3 * a3 - (a1 + a2 + a3))) = 9 * v := by
  have h3a : ∀ x y z : Int, (3 * x - (x + y + z)) + (3 * y - (x + y + z)) + (3 * z - (x + y + z)) = 0 := by
    intro x y z
    have e3 : ∀ t : Int, 3 * t = t + t + t := fun t => by
      rw [show (3 : Int) = 1 + 1 + 1 by rfl, Int.add_mul, Int.add_mul, Int.one_mul]
    rw [e3 x, e3 y, e3 z]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    have e0 : (x + x + x + (-x + -y + -z)) + (y + y + y + (-x + -y + -z)) +
        (z + z + z + (-x + -y + -z)) =
        (x + -x) + (x + -x) + (x + -x) +
        (y + -y) + (y + -y) + (y + -y) +
        (z + -z) + (z + -z) + (z + -z) := by ac_rfl
    rw [e0]
    simp only [Int.add_right_neg, Int.add_zero]
  have e9 : (3 * v + (3 * a1 - (a1 + a2 + a3))) +
      (3 * v + (3 * a2 - (a1 + a2 + a3))) +
      (3 * v + (3 * a3 - (a1 + a2 + a3))) =
      (3 * v + 3 * v + 3 * v) +
      ((3 * a1 - (a1 + a2 + a3)) + (3 * a2 - (a1 + a2 + a3)) + (3 * a3 - (a1 + a2 + a3))) := by ac_rfl
  rw [e9, h3a a1 a2 a3, Int.add_zero]
  rw [show (9 : Int) = 3 + 3 + 3 by rfl, Int.add_mul, Int.add_mul]

theorem dueling_argmax_order_preserved (v m a1 a2 : Int) (h : a1 <= a2) :
    v + a1 - m <= v + a2 - m := by
  have h1 := Int.add_le_add_left h v
  exact Int.add_le_add_right h1 (-m)

theorem densified_reward_decay_step (k rt1 : Int)
    (hk0 : 0 <= k) (hk1 : k <= 1) (hr : 0 <= rt1) :
    0 <= k * rt1 ∧ k * rt1 <= rt1 := by
  have p1 : 0 <= k * rt1 := Int.mul_nonneg hk0 hr
  have p2 : k * rt1 <= rt1 := by
    have hm := Int.mul_le_mul_of_nonneg_right hk1 hr
    rw [Int.one_mul] at hm
    exact hm
  exact ⟨p1, p2⟩

theorem terminal_improvement_bonus_nonneg (u imp : Int)
    (hu : 0 <= u) (hi : 0 <= imp) :
    u <= u + imp := by
  have _gu := hu
  have ht := Int.add_le_add_left hi u
  rw [Int.add_zero] at ht
  exact ht

theorem invalid_edit_penalty_below_zero (lam : Int) (h : 0 < lam) :
    -lam < 0 := by
  have ht := Int.add_lt_add_right h (-lam)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem population_prob_floor (wPart rhoShare : Int)
    (hw : 0 <= wPart) :
    rhoShare <= wPart + rhoShare := by
  have ht := Int.add_le_add_right hw rhoShare
  rw [Int.zero_add] at ht
  exact ht

theorem exploration_weight_complement (rho : Int) :
    (1 - rho) + rho = 1 :=
  Int.sub_add_cancel 1 rho

theorem reliability_threshold_gap (eta etaMin : Int) (h : eta < etaMin) :
    0 < etaMin - eta :=
  Int.sub_pos_of_lt h

theorem topology_dag_edge_bound (nEdges nMax : Int) (h : nEdges <= nMax) :
    0 <= nMax - nEdges :=
  Int.sub_nonneg_of_le h

theorem ddqn_target_bellman_add (r qNext : Int)
    (hr : 0 <= r) (hq : 0 <= qNext) :
    0 <= r + qNext :=
  Int.add_nonneg hr hq

theorem gamma_discount_monotone (g1 g2 q : Int)
    (hg : g1 <= g2) (hq : 0 <= q) :
    g1 * q <= g2 * q :=
  Int.mul_le_mul_of_nonneg_right hg hq

theorem trajectory_step_decrement (t tPrime : Int) (h : t < tPrime) :
    0 < tPrime - t :=
  Int.sub_pos_of_lt h

theorem multihead_embed_dim_prod (h d : Int) (hh : 0 <= h) (hd : 0 <= d) :
    0 <= h * d :=
  Int.mul_nonneg hh hd

theorem simplex_pop_sum_two (p1 p2 : Int) (h : p1 + p2 = 1) :
    1 - p1 = p2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem terminal_step_no_future_discount (r : Int) :
    1 * r = r :=
  Int.one_mul r

theorem action_advantage_zero_sum_two (a1 a2 : Int) (h : a1 + a2 = 0) :
    a1 = -a2 := by
  apply Int.add_left_cancel (a := a2)
  rw [Int.add_comm a2 a1, h, Int.add_right_neg]

theorem valid_transition_survival (d : Int) (hd : d = 0) :
    1 - d = 1 := by
  rw [hd, Int.sub_zero]

theorem terminal_transition_done (d : Int) (hd : d = 1) :
    1 - d = 0 := by
  rw [hd, Int.sub_self]

theorem workflow_utility_gain_pos (uNew uOld : Int) (h : uOld < uNew) :
    0 < uNew - uOld :=
  Int.sub_pos_of_lt h

theorem zero_action_advantage_null : (0 : Int) + 0 = 0 := rfl

end MorphFlowTopology
