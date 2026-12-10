namespace MetricGraphFujita

theorem fujita_critical_cleared (p d : Int) (h : p * d = d + 2) :
    (p - 1) * d = 2 := by
  rw [Int.sub_mul, Int.one_mul, h, Int.add_comm, Int.add_sub_cancel]

theorem fujita_from_excess (p d : Int) (h : (p - 1) * d = 2) :
    p * d = d + 2 := by
  rw [Int.sub_mul, Int.one_mul] at h
  have hs := congrArg (fun x => x + d) h
  rw [Int.sub_add_cancel, Int.add_comm 2 d] at hs
  exact hs

theorem inhomogeneous_alpha_cleared (p d a : Int)
    (h : p * d = d + 2 * (1 + a)) :
    (p - 1) * d = 2 * (1 + a) := by
  rw [Int.sub_mul, Int.one_mul, h, Int.add_comm, Int.add_sub_cancel]

theorem fujita_d1_value : (1 : Int) + 2 = 3 := rfl

theorem fujita_d2_value : (2 : Int) * 2 = 2 + 2 := rfl

theorem supercritical_margin_pos (p pf : Int) (h : pf < p) :
    0 < p - pf :=
  Int.sub_pos_of_lt h

theorem subcritical_deficit_pos (p pf : Int) (h : p < pf) :
    0 < pf - p :=
  Int.sub_pos_of_lt h

theorem semigroup_l1_contraction (n0 n1 : Int) (h : n1 <= n0) :
    0 <= n0 - n1 :=
  Int.sub_nonneg_of_le h

theorem semigroup_decay_monotone (c u1 u2 : Int) (hc : 0 <= c) (hu : u1 <= u2) :
    c * u1 <= c * u2 :=
  Int.mul_le_mul_of_nonneg_left hu hc

theorem spectral_gap_pos (w : Int) (hw : 1 <= w) :
    0 < w :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hw

theorem ultracontractive_time_pos (t tu : Int) (ht : tu <= t) (htu : 1 <= tu) :
    0 < t :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) (Int.le_trans htu ht)

theorem metric_graph_kirchhoff_sum (f1 f2 f3 : Int)
    (h : f1 + f2 + f3 = 0) :
    f1 + f2 = -f3 := by
  have ht := congrArg (fun x => x + (-f3)) h
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, Int.zero_add] at ht
  exact ht

theorem comparison_principle_sub_super (u w : Int) (h : u <= w) :
    0 <= w - u :=
  Int.sub_nonneg_of_le h

theorem global_existence_small_data (eps delta : Int) (h : eps <= delta) :
    0 <= delta - eps :=
  Int.sub_nonneg_of_le h

theorem blowup_time_inv_bound (t1 t2 : Int) (h : t1 <= t2) :
    t1 + 1 <= t2 + 1 :=
  Int.add_le_add_right h 1

theorem polynomial_forcing_monotone (t p : Int) (ht : 0 <= t) (hp : 0 <= p) :
    0 <= t * p :=
  Int.mul_nonneg ht hp

theorem positive_initial_mass_kept (m0 mt : Int) (hm : 0 < m0) (heq : m0 <= mt) :
    0 < mt :=
  Int.lt_of_lt_of_le hm heq

theorem c4_eigenvalue_trace_sum : (0 : Nat) + 2 + 2 + 4 = 8 := rfl

theorem forcing_alpha_zero_recovers (d : Int) :
    2 * (1 + (0 : Int)) + d = d + 2 := by
  rw [Int.add_zero, Int.mul_one, Int.add_comm]

theorem trivial_zero_solution : (0 : Int) + 0 = 0 := rfl

end MetricGraphFujita
