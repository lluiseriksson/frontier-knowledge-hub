namespace DegreeResourceCalculus

theorem sep_conj_comm_credits (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem sep_conj_assoc_credits (c1 c2 c3 : Nat) :
    (c1 + c2) + c3 = c1 + (c2 + c3) :=
  Nat.add_assoc c1 c2 c3

theorem pool_soundness_card_bound (w p : Nat) (h : w <= p) :
    w <= p + 0 := by
  rw [Nat.add_zero]
  exact h

theorem allowance_credit_window (m g cap : Nat) (h1 : m <= g) (h2 : g <= cap) :
    m <= cap :=
  Nat.le_trans h1 h2

theorem exactly_m_credits_sandwich (g m : Nat) (h1 : m <= g) (h2 : g <= m) :
    g = m :=
  Nat.le_antisymm h2 h1

theorem term_load_cap_satisfied (c1 c2 lmax : Nat) (h : c1 + c2 <= lmax) :
    c1 <= lmax :=
  Nat.le_trans (Nat.le_add_right c1 c2) h

theorem disjoint_witness_sum (w1 w2 w : Int) (h : w1 + w2 = w) :
    w - w1 = w2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem injective_lift_preserves_count (n : Nat) :
    n + 0 = n :=
  Nat.add_zero n

theorem attempt_limit_strict (att cap : Nat) (h : att < cap) :
    att + 1 <= cap :=
  h

theorem regroup_pair_total (x1 y1 x2 y2 : Nat) :
    (x1 + y1) + (x2 + y2) = (x1 + x2) + (y1 + y2) := by
  ac_rfl

theorem passing_subset_le_sat (p s : Nat) (h : p <= s) :
    p <= s + 1 :=
  Nat.le_trans h (Nat.le_succ s)

theorem coreq_prereq_monotone (a b c : Nat) (h1 : a <= b) (h2 : b <= c) :
    a <= c :=
  Nat.le_trans h1 h2

theorem safe_request_nonempty (sz : Nat) (h : 1 <= sz) :
    0 < sz :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h

theorem prior_credit_allowance_nonneg (k : Int) (hk : 0 <= k) :
    0 <= k + 0 := by
  rw [Int.add_zero]
  exact hk

theorem degree_minimum_credit_gap (req earned : Int) (h : req <= earned) :
    0 <= earned - req :=
  Int.sub_nonneg_of_le h

theorem schedule_horizon_positive (d : Nat) : 0 < d + 1 := Nat.zero_lt_succ d

theorem pool_disjoint_union_le (p1 p2 u : Nat) (h : p1 + p2 <= u) :
    p2 <= u :=
  Nat.le_trans (Nat.le_add_left p2 p1) h

theorem improvement_attempt_slack (att amax : Int) (h : att < amax) :
    0 < amax - att :=
  Int.sub_pos_of_lt h

theorem multi_term_credit_telescoping (s0 s1 s2 : Int) :
    (s1 - s0) + (s2 - s1) = s2 - s0 := by
  simp only [Int.sub_eq_add_neg]
  have g : s1 + -s0 + (s2 + -s1) = s2 + -s0 + (s1 + -s1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem requirement_equivalence_refl (r : Nat) : r = r := rfl

end DegreeResourceCalculus
