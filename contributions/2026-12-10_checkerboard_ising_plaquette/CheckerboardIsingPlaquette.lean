namespace CheckerboardIsingPlaquette

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem hadamard_odd_square_diag :
    (1 : Int) * 1 + (-1) * (-1) = 2 := rfl

theorem frustrated_gap_strictly_larger (z : Int) (hz : 0 < z) :
    2 * (1 - z) < 2 - z := by
  rw [Int.mul_sub, Int.mul_one]
  simp only [Int.sub_eq_add_neg]
  have hlt : -(2 * z) < -z := by
    apply Int.neg_lt_neg
    rw [Int.two_mul]
    have ha := Int.add_lt_add_left hz z
    rw [Int.add_zero] at ha
    exact ha
  exact Int.add_lt_add_left hlt 2

theorem gap_difference_exact (z : Int) :
    (2 - z) - (2 - 2 * z) = z := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.two_mul]
  have g : 2 + -z + (-2 + (z + z)) = z + (2 + -2) + (-z + z) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem unfrustrated_tau_positive_numerator (f z : Int) (hf : 0 <= f) :
    0 <= 2 * f * (z * z) :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) hf) (sq_nonneg z)

theorem product_chain_two_minus_z_pos (z : Int) (hz : z < 1) :
    0 < 2 - z := by
  have hlt : z < 2 := Int.lt_trans hz (Int.le.intro 0 rfl : (1 : Int) < 2)
  exact Int.sub_pos_of_lt hlt

theorem spectral_gap_lower_bound (z : Int) (hz : z < 1) :
    0 < 1 - z :=
  Int.sub_pos_of_lt hz

theorem local_drift_even_pos (a : Int) (ha : a < 1) :
    0 < 1 - a :=
  Int.sub_pos_of_lt ha

theorem unfrustrated_count_monotone (r : Nat) (hr : 1 <= r) :
    0 < r :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hr

theorem spin_system_size_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem autocorrelation_sum_nonneg (c : Int) (hc : 0 <= c) :
    0 <= 1 + 2 * c :=
  Int.le_trans (Int.le.intro 1 rfl : (0 : Int) <= 1)
    (Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 2 rfl) hc))

theorem variational_dirichlet_nonneg (k isk : Int) (h : 0 <= k * isk) :
    0 <= 2 * (k * isk) :=
  Int.mul_nonneg (Int.le.intro 2 rfl) h

theorem magnetization_zero_trace : (1 : Int) + (-1) = 0 := rfl

theorem plaquette_edges_four : (2 : Nat) + 2 = 4 := rfl

theorem checkerboard_bipartition (ne no n : Nat) (h : ne + no = n) :
    n - ne = no := by
  rw [<- h, Nat.add_sub_cancel_left]

theorem inverse_temp_k_nonneg (k : Int) (hk : 0 <= k) :
    0 <= 4 * k :=
  Int.mul_nonneg (Int.le.intro 4 rfl) hk

theorem fiber_projection_gap (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem markov_chain_lag_step (t : Nat) : t < t + 1 := Nat.lt_succ_self t

theorem zero_unfrustrated_plaquettes (f : Int) (hf : f = 0) :
    f * 2 = 0 := by
  rw [hf, Int.zero_mul]

theorem relaxation_time_assoc (t1 t2 t3 : Int) :
    (t1 + t2) + t3 = t1 + (t2 + t3) :=
  Int.add_assoc t1 t2 t3

theorem coupling_weight_w_nonneg (w : Int) (hw : 0 <= w) :
    0 <= 16 * w :=
  Int.mul_nonneg (Int.le.intro 16 rfl) hw

end CheckerboardIsingPlaquette
