namespace ChromaticCycleSpectral

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem clique_spectral_bound_tight (k : Int) :
    (2 * k - (k - 1)) * (2 * k - (k - 1)) = (k + 1) * (k + 1) := by
  have hk : 2 * k - (k - 1) = k + 1 := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.two_mul k]
    have g : k + k + (-k + 1) = k + 1 + (k + -k) := by ac_rfl
    rw [g, Int.add_right_neg, Int.add_zero]
  rw [hk]

theorem spectral_variance_nonneg (xu xm xv : Int) :
    0 <= (xu - xm) * (xu - xm) + xv * xv :=
  Int.add_nonneg (sq_nonneg (xu - xm)) (sq_nonneg xv)

theorem chromatic_threshold_gap (l : Nat) :
    (l + 3) / 2 = (l + 1) / 2 + 1 := by
  have h2 : l + 3 = (l + 1) + 2 := Nat.add_assoc l 1 2
  rw [h2, Nat.add_div_right (l + 1) (Nat.zero_lt_succ 1)]

theorem bipartite_cross_degree_nonneg (d u : Int) (hd : 0 <= d) (hu : d <= u) :
    0 <= d * (u - d) :=
  Int.mul_nonneg hd (Int.sub_nonneg_of_le hu)

theorem potential_drop_nonneg (eps m_i m_next : Int)
    (he : 0 <= eps) (hm : m_next <= m_i) :
    0 <= eps * (m_i - m_next) :=
  Int.mul_nonneg he (Int.sub_nonneg_of_le hm)

theorem spectral_flatness_slack (s1 s2 u v : Int)
    (h1 : s1 <= u) (h2 : s2 <= v) :
    s1 + s2 <= u + v :=
  Int.add_le_add h1 h2

theorem connected_extremal_edges_pos (m : Nat) (hm : 1 <= m) :
    0 < m :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hm

theorem cycle_forbidden_min_len (l : Nat) (hl : 4 <= l) :
    3 < l :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 3) hl

theorem rayleigh_quotient_le_bound (r num den : Int)
    (hden : 0 < den) (h : num <= r * den) :
    0 <= r * den - num := by
  have _hd := hden
  exact Int.sub_nonneg_of_le h

theorem odd_cycle_bipartite_free : (2 : Nat) < 3 := Nat.lt_succ_self 2

theorem completion_mass_tail_nonneg (y1 y2 : Int) :
    0 <= y1 * y1 + y2 * y2 :=
  Int.add_nonneg (sq_nonneg y1) (sq_nonneg y2)

theorem triangle_free_chromatic_two : (2 : Nat) <= 2 := Nat.le_refl 2

theorem regular_degree_sum_even (m : Nat) :
    2 * m = m + m :=
  Nat.two_mul m

theorem spectral_gap_monotone (p1 p2 p3 : Int) (h1 : p1 <= p2) (h2 : p2 <= p3) :
    p1 <= p3 :=
  Int.le_trans h1 h2

theorem turan_edge_complement (e_r cross delta : Int)
    (h : delta = e_r + cross) :
    delta - e_r = cross := by
  rw [h, Int.add_comm e_r cross, Int.add_sub_cancel]

theorem vector_unit_norm_clear (u v : Int) (h : u + v = 1) :
    1 - u = v := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem eigenvalues_symm_trace_zero (lam : Int) :
    lam + (-lam) = 0 :=
  Int.add_right_neg lam

theorem vertex_partition_total (nu nv nr n : Int) (h : nu + nv + nr = n) :
    n - (nu + nv) = nr := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem delta_residual_pos (m h : Int) (hm : h < m) :
    0 < m - h :=
  Int.sub_pos_of_lt hm

theorem cycle_upper_slack_nonneg (rhs lhs : Int) (h : lhs <= rhs) :
    0 <= rhs - lhs :=
  Int.sub_nonneg_of_le h

end ChromaticCycleSpectral
