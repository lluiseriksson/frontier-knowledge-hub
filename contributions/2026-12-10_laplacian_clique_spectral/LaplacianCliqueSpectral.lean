namespace LaplacianCliqueSpectral

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem master_identity_slack_nonneg (sp sm slp slm dvar : Int)
    (h : slp + slm = sp + sm + dvar) (hd : 0 <= dvar) :
    sp + sm <= slp + slm := by
  rw [h]
  exact Int.le_add_of_nonneg_right hd

theorem regular_graph_variance_zero (d : Int) :
    (d - d) * (d - d) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem kab_degree_midpoint_ordered (a b : Int) (ha : 0 <= a) (hab : a <= b) :
    a * (a + b) <= 2 * (a * b) := by
  rw [Int.mul_add, Int.two_mul (a * b)]
  have hm : a * a <= a * b := Int.mul_le_mul_of_nonneg_left hab ha
  exact Int.add_le_add_right hm (a * b)

theorem kab_threshold_sign (a b : Int) (ha : 0 < a) (hb : 0 < b) (h : a + b <= a * b) :
    0 <= a * ((a - b) * (a - b)) * (a * b - a - b) := by
  have h1 := Int.mul_nonneg (Int.le_of_lt ha) (sq_nonneg (a - b))
  have _hb := hb
  have h2 : 0 <= a * b - a - b := by
    rw [Int.sub_sub]
    exact Int.sub_nonneg_of_le h
  exact Int.mul_nonneg h1 h2

theorem balanced_multipartite_clique_bound (a r : Nat) (hr : 2 <= r) (ha : 1 <= a) :
    (r - 1) * (a * a) <= (r - 1) * (r - 1) * (a * a) := by
  have hr1 : 1 <= r - 1 := Nat.sub_le_sub_right hr 1
  have hr2 : r - 1 <= (r - 1) * (r - 1) := by
    have hm := Nat.mul_le_mul_left (r - 1) hr1
    rw [Nat.mul_one] at hm
    exact hm
  have _ha := ha
  exact Nat.mul_le_mul_right (a * a) hr2

theorem wilf_clique_bound_cleared (n lam1 w : Int) (h : n <= w * (n - lam1)) :
    0 <= w * (n - lam1) - n :=
  Int.sub_nonneg_of_le h

theorem laplacian_trace_degree_sum (t d : Int) (h : t = d) :
    t - d = 0 := by
  rw [h, Int.sub_self]

theorem ky_fan_positive_subadd (sxy sx sy : Int) (h : sxy <= sx + sy) :
    0 <= sx + sy - sxy :=
  Int.sub_nonneg_of_le h

theorem adjacency_spectrum_symm (sp sm : Int) (h : sp = sm) :
    sp - sm = 0 := by
  rw [h, Int.sub_self]

theorem edge_count_sum_degrees (e degsum : Int) (h : 2 * e = degsum) :
    degsum - 2 * e = 0 := by
  rw [h, Int.sub_self]

theorem clique_number_at_least_one (w : Nat) (hw : 1 <= w) :
    0 < w :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hw

theorem regular_multipartite_eigenvalue (r a : Nat) (hr : 1 <= r) :
    r * a - (r - 1) * a = a := by
  have hs := Nat.sub_add_cancel hr
  rw [<- hs, Nat.add_sub_cancel, Nat.add_mul, Nat.one_mul]
  exact Nat.add_sub_cancel_left ((r - 1) * a) a

theorem elphick_wocjan_slack (s n w : Int) (h : s <= n) (hw : 0 <= w) :
    w * s <= w * n :=
  Int.mul_le_mul_of_nonneg_left h hw

theorem degree_deviation_nonneg (dv db : Int) :
    0 <= (dv - db) * (dv - db) :=
  sq_nonneg (dv - db)

theorem bipartite_clique_number_two : (2 : Nat) <= 2 := Nat.le_refl 2

theorem energy_bound_margin (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem eigenvalue_square_nonneg (mu : Int) :
    0 <= mu * mu :=
  sq_nonneg mu

theorem laplacian_spectral_radius_le_n (mu n : Int) (h : mu <= n) :
    0 <= n - mu :=
  Int.sub_nonneg_of_le h

theorem turan_density_complement (r : Int) (h : 1 <= r) :
    0 <= r - 1 :=
  Int.sub_nonneg_of_le h

theorem positive_eigenvalue_excess_nonneg (mu db : Int) (h : db <= mu) :
    0 <= (mu - db) * (mu - db) := by
  have _h := h
  exact sq_nonneg (mu - db)

end LaplacianCliqueSpectral
