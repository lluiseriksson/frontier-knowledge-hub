namespace DistributedQuantumWalkingCat

theorem total_logical_qubits (m q : Nat) (hm : m = 19) (hq : q = 22) :
    m * q = 418 := by
  subst hm; subst hq; decide

theorem bell_fidelity_exceeds_ninety_five (fn fd : Nat) (hfn : fn = 122) (hfd : fd = 125) :
    19 * fd < 20 * fn := by
  subst hfn; subst hfd; decide

theorem entanglement_rate_exceeds_two_khz (rn rd : Nat) (hrn : rn = 21) (hrd : rd = 10) :
    2 * rd <= rn := by
  subst hrn; subst hrd; decide

theorem bell_error_numerator (fn fd : Nat) (hfn : fn = 122) (hfd : fd = 125) :
    fd - fn = 3 := by
  subst hfn; subst hfd; decide

theorem modular_capacity_add (m1 m2 q : Nat) :
    (m1 + m2) * q = m1 * q + m2 * q :=
  Nat.add_mul m1 m2 q

theorem module_budget_monotone {m1 m2 q : Nat} (h : m1 <= m2) :
    m1 * q <= m2 * q :=
  Nat.mul_le_mul_right q h

theorem remote_schedule_nonneg (k d : Nat) :
    0 <= k * d :=
  Nat.zero_le _

theorem shuttling_round_bound {s g : Nat} (h : g <= 3 * s) :
    g + s <= 4 * s := by
  have h1 : g + s <= 3 * s + s := Nat.add_le_add_right h s
  have h2 : 3 * s + s = 4 * s := by
    calc 3 * s + s = 3 * s + 1 * s := by rw [Nat.one_mul]
      _ = (3 + 1) * s := (Nat.add_mul 3 1 s).symm
  rw [h2] at h1
  exact h1

theorem buffer_pipeline_clearance (m rate_num rate_den cycles_t : Nat)
    (hm : m = 19) (hrn : rate_num = 21) (hrd : rate_den = 10) (hct : cycles_t = 20) :
    cycles_t * rate_den < m * rate_num := by
  subst hm; subst hrn; subst hrd; subst hct; decide

theorem distillation_error_shrinks (e_num e_den : Nat) (he : e_num = 3) (hd : e_den = 125) :
    10 * e_num * e_num < e_num * e_den := by
  subst he; subst hd; decide

theorem module_routing_symmetry (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem depth_sum_bounds {d1 d2 b1 b2 : Nat} (h1 : d1 <= b1) (h2 : d2 <= b2) :
    d1 + d2 <= b1 + b2 :=
  Nat.add_le_add h1 h2

theorem swap_pair_count (m : Nat) (hm : m = 19) :
    m * (m - 1) = 342 := by
  subst hm; decide

theorem qubit_allocation_positive {m q : Nat} (hm : 0 < m) (hq : 0 < q) :
    0 < m * q :=
  Nat.mul_pos hm hq

theorem pipelined_cycles_slack {t_mono t_comm budget : Nat}
    (h1 : t_mono <= budget) (h2 : t_comm <= t_mono) :
    t_comm <= budget :=
  Nat.le_trans h2 h1

theorem parity_check_even_count (n : Nat) :
    (2 * n) % 2 = 0 :=
  Nat.mul_mod_right 2 n

theorem logical_distance_threshold (d : Nat) (hd : 3 <= d) :
    1 <= (d - 1) / 2 :=
  have h2 : 2 <= d - 1 := Nat.le_sub_of_add_le hd
  (Nat.div_le_div_right h2 : 2 / 2 <= (d - 1) / 2)

theorem syndrome_latency_product (r c k : Nat) :
    (r * c) * k = r * (c * k) :=
  Nat.mul_assoc r c k

theorem fault_gap_strict {p1 p2 q1 q2 : Nat} (h : p1 * q2 < p2 * q1) :
    p1 * q2 + 1 <= p2 * q1 :=
  h

theorem monolithic_match_exact (t_m t_d overhead : Nat)
    (h : t_d = t_m + overhead) (ho : overhead = 0) :
    t_d = t_m := by
  rw [ho, Nat.add_zero] at h
  exact h

end DistributedQuantumWalkingCat
