namespace HyperHoareRelationally

theorem trace_length_sum_cap (t0 t1 n0 n1 : Nat)
    (h0 : t0 <= n0) (h1 : t1 <= n1) :
    t0 + t1 <= n0 + n1 :=
  Nat.add_le_add h0 h1

theorem trace_length_first_upper (t0 t1 n0 : Nat) (h : t0 <= n0) :
    t0 <= n0 + t1 :=
  Nat.le_trans h (Nat.le_add_right n0 t1)

theorem loop_free_wp_shift (x0 x1 : Int) (h : x0 <= x1 + 1) :
    x0 + 2 <= x1 + 3 := by
  have h1 : x0 + 2 <= (x1 + 1) + 2 := Int.add_le_add_right h 2
  have heq : (x1 + 1) + 2 = x1 + 3 := by ac_rfl
  rw [heq] at h1
  exact h1

theorem weakest_pre_reverse (x0 x1 : Int) (h : x0 + 2 <= x1 + 3) :
    x0 <= x1 + 1 := by
  have h1 := Int.add_le_add_right h (-2)
  have h2 : (2 : Int) + -2 = 0 := rfl
  have h3 : (3 : Int) + -2 = 1 := rfl
  have hl : (x0 + 2) + -2 = x0 := by rw [Int.add_assoc, h2, Int.add_zero]
  have hr : (x1 + 3) + -2 = x1 + 1 := by rw [Int.add_assoc, h3]
  rw [hl, hr] at h1
  exact h1

theorem soundness_strengthen_pre (p1 p2 p3 : Int) (h1 : p1 <= p2) (h2 : p2 <= p3) :
    p1 <= p3 :=
  Int.le_trans h1 h2

theorem soundness_weaken_post (q1 q2 : Int) (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem witness_satisfiability_nonneg (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem relational_run_symmetry (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem zero_steps_identity (t : Nat) :
    t + 0 = t :=
  Nat.add_zero t

theorem frame_rule_preservation (f x : Int) :
    (f + x) - f = x := by
  rw [Int.add_comm f x, Int.add_sub_cancel]

theorem sequential_compose_wp (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem hyper_assertion_monotone (a b c : Int) (h : a <= b) :
    a + c <= b + c :=
  Int.add_le_add_right h c

theorem disjoint_trace_events (e1 e2 n : Nat) (h : e1 + e2 = n) :
    n - e1 = e2 := by
  rw [← h, Nat.add_comm e1 e2, Nat.add_sub_cancel]

theorem completeness_derivation_depth (d : Nat) :
    d < d + 1 :=
  Nat.lt_succ_self d

theorem empty_set_states_zero : (0 : Nat) + 0 = 0 := rfl

theorem program_state_projection (s0 s1 : Int) (h : s0 = s1) :
    s0 - s1 = 0 := by
  rw [h, Int.sub_self]

theorem non_interference_diff_zero (v1 v2 : Int) (h : v1 = v2) :
    0 <= v2 - v1 := by
  rw [h, Int.sub_self]
  exact Int.le_refl 0

theorem deterministic_transition_unique (y1 y2 z : Int) (h1 : y1 = z) (h2 : y2 = z) :
    y1 = y2 := by
  rw [h1, h2]

theorem cardinality_min_cap (n c : Nat) (h : c <= n) :
    0 <= n - c := by
  have _h := h
  exact Nat.zero_le (n - c)

theorem assertion_equivalence_refl (a : Int) :
    a - a = 0 :=
  Int.sub_self a

end HyperHoareRelationally
