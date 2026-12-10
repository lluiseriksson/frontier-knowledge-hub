namespace ClassicalQuantumEquilibrium

theorem gram_trace_psd_nonneg (o a b : Int)
    (ho : 0 <= o) (hb : 0 <= b) :
    0 <= o * (a * a) * b := by
  have sq : 0 <= a * a := by
    match Int.le_total 0 a with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg (Int.mul_nonneg ho sq) hb

theorem signed_crossing_same_pair (a : Int) :
    1 * 1 = 1 * 1 + (a - a) * (a - a) := by
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem signed_crossing_anti_pair :
    (0 : Int) * 0 = 1 * 1 + (1 - 0) * (0 - 1) := rfl

theorem free_energy_sandwich_gap (fh hp z : Int)
    (h1 : hp <= fh + z) :
    hp + z <= fh + 2 * z := by
  have h2 := Int.add_le_add_right h1 z
  rw [Int.add_assoc fh z z, ← Int.two_mul z] at h2
  exact h2

theorem weyl_eigenvalue_perturbation (ea eb diff : Int)
    (h : ea - eb <= diff) :
    ea <= eb + diff := by
  have h1 := Int.add_le_add_left h eb
  have hl : eb + (ea - eb) = ea := by
    rw [Int.sub_eq_add_neg, Int.add_comm ea (-eb)]
    have har : eb + (-eb + ea) = (eb + -eb) + ea := (Int.add_assoc eb (-eb) ea).symm
    have ze : eb + -eb = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    rw [har, ze, Int.zero_add]
  rw [hl] at h1
  exact h1

theorem normalized_hamiltonian_upper (p1 p2 h1 h2 : Int)
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hsum : p1 + p2 = 1)
    (hb1 : h1 <= 1) (hb2 : h2 <= 1) :
    p1 * h1 + p2 * h2 <= 1 := by
  have h_1 := Int.mul_le_mul_of_nonneg_left hb1 hp1
  have h_2 := Int.mul_le_mul_of_nonneg_left hb2 hp2
  have h3 := Int.add_le_add h_1 h_2
  rw [Int.mul_one, Int.mul_one, hsum] at h3
  exact h3

theorem normalized_hamiltonian_lower (p1 p2 h1 h2 : Int)
    (hp1 : 0 <= p1) (hp2 : 0 <= p2) (hsum : p1 + p2 = 1)
    (hb1 : -1 <= h1) (hb2 : -1 <= h2) :
    -1 <= p1 * h1 + p2 * h2 := by
  have h_1 := Int.mul_le_mul_of_nonneg_left hb1 hp1
  have h_2 := Int.mul_le_mul_of_nonneg_left hb2 hp2
  have h3 := Int.add_le_add h_1 h_2
  rw [Int.mul_neg, Int.mul_one, Int.mul_neg, Int.mul_one, ← Int.neg_add, hsum] at h3
  exact h3

theorem sector_cooling_entropy_gap (e0 logd b_e rem : Int)
    (h : e0 + logd <= rem) (hb : 0 <= b_e) :
    e0 + logd <= rem + b_e :=
  Int.le_trans h (Int.le_add_of_nonneg_right hb)

theorem k_local_support_bound (v k : Nat) (h : v <= k) :
    0 <= k - v := by
  have _h := h
  exact Nat.zero_le (k - v)

theorem partition_function_pos (z : Int) (hz : 0 < z) :
    0 < z + 0 := by
  rw [Int.add_zero]
  exact hz

theorem tensor_network_bond_monotone (b1 b2 : Nat) (h : b1 <= b2) :
    b1 <= b2 + 1 :=
  Nat.le_trans h (Nat.le_succ b2)

theorem interaction_strength_sum (j1 j2 : Int) :
    j1 + j2 = j2 + j1 :=
  Int.add_comm j1 j2

theorem gibbs_beta_scale_pos (b e : Int) (hb : 0 < b) (he : 0 < e) :
    0 < b * e :=
  Int.mul_pos hb he

theorem operator_norm_shift_cancel (x s : Int) :
    (x + s) - s = x :=
  Int.add_sub_cancel x s

theorem expander_degree_step (d : Nat) :
    d < d + 1 :=
  Nat.lt_succ_self d

theorem ground_state_diff_zero (e : Int) :
    e - e = 0 :=
  Int.sub_self e

theorem trace_linearity_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem spin_count_n_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem transverse_field_coupling_one (h : Int) :
    h * 1 = h :=
  Int.mul_one h

theorem paired_trace_symm (t1 t2 : Int) (h : t1 = t2) :
    t1 - t2 = 0 := by
  rw [h, Int.sub_self]

end ClassicalQuantumEquilibrium
