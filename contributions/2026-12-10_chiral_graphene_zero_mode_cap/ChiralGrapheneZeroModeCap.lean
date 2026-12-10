namespace ChiralGrapheneZeroModeCap

theorem zero_mode_cap_residual (n k : Int) (hnk : k <= n) :
    0 <= (n - k) * (n - k + 1) := by
  have h1 : 0 <= n - k := Int.sub_nonneg_of_le hnk
  have h2 : 0 <= n - k + 1 := Int.add_nonneg h1 (Int.le.intro 1 rfl)
  exact Int.mul_nonneg h1 h2

theorem chiral_zero_mode_triangular_cap (n k : Int) (hnk : k <= n) :
    2 * k * n - k * (k - 1) <= n * (n + 1) := by
  have hrem : 0 <= (n - k) * (n - k + 1) := zero_mode_cap_residual n k hnk
  have hsubk : 2 * k * n - k * (k - 1) = (k * n + k * n) + -(k * k + -k) := by
    rw [Int.two_mul, Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.mul_add k k (-1), Int.mul_neg k 1, Int.mul_one k]
  have hlhs :
      n * (n + 1) - (2 * k * n - k * (k - 1)) =
      (n * n + n) + (k * k + -(k * n) + -(k * n) + -k) := by
    rw [hsubk, Int.mul_add n n 1, Int.mul_one n, Int.sub_eq_add_neg]
    rw [Int.neg_add, Int.neg_neg, Int.neg_add, Int.mul_comm k n]
    ac_rfl
  have hrhs :
      (n - k) * (n - k + 1) =
      (n * n + n) + (k * k + -(k * n) + -(k * n) + -k) := by
    rw [Int.sub_eq_add_neg, Int.mul_add (n + -k) (n + -k) 1, Int.mul_one]
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_comm n k]
    ac_rfl
  have hid : n * (n + 1) - (2 * k * n - k * (k - 1)) = (n - k) * (n - k + 1) := by
    rw [hlhs, hrhs]
  exact Int.le_of_sub_nonneg (by rw [hid]; exact hrem)

theorem dirac_anticomm_diag (p1 p2 : Int) :
    0 <= p1 * p1 + p2 * p2 := by
  have h1 : 0 <= p1 * p1 := by
    match Int.le_total 0 p1 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  have h2 : 0 <= p2 * p2 := by
    match Int.le_total 0 p2 with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg h1 h2

theorem triangular_number_pos (n : Nat) :
    0 < (n + 1) * (n + 2) :=
  Nat.mul_pos (Nat.succ_pos n) (Nat.succ_pos (n + 1))

theorem peierls_plaquette_sum_zero (f1 f2 f3 f4 : Int)
    (h1 : f1 = 1) (h2 : f2 = -1) (h3 : f3 = 2) (h4 : f4 = -2) :
    (f1 + f2) + (f3 + f4) = 0 := by
  rw [h1, h2, h3, h4]
  rfl

theorem sublattice_spinor_dim : (1 : Nat) + 1 = 2 := rfl

theorem layer_index_bounded (k n : Nat) (h : k <= n) :
    0 <= n - k := by
  have _h := h
  exact Nat.zero_le (n - k)

theorem max_degeneracy_n_one : (2 : Int) * 1 * 1 - 1 * (1 - 1) = 1 * (1 + 1) := rfl

theorem max_degeneracy_n_two : (2 : Int) * 2 * 2 - 2 * (2 - 1) = 2 * (2 + 1) := rfl

theorem chiral_stacking_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    n1 * (n1 + 1) <= n2 * (n2 + 1) :=
  Nat.mul_le_mul h (Nat.add_le_add_right h 1)

theorem fermi_momentum_norm (kx ky : Int) :
    kx * kx + ky * ky = ky * ky + kx * kx :=
  Int.add_comm (kx * kx) (ky * ky)

theorem curl_magnetic_flux_antisymm (dxa dya : Int) :
    (dxa - dya) + (dya - dxa) = 0 := by
  have h1 : dya + -dya = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h2 : dxa + -dxa = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-dya) dya (-dxa), Int.add_comm (-dya) dya, h1, Int.zero_add]
  exact h2

theorem vector_potential_gauge_shift (ay x c : Int) :
    (ay + c) - (x + c) = ay - x := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have hc : c + -c = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (ay + c) + (-x + -c) = (ay + -x) + (c + -c) := by ac_rfl
  rw [heq, hc, Int.add_zero]

theorem multilayer_step_add (l1 l2 : Nat) :
    l1 + l2 = l2 + l1 :=
  Nat.add_comm l1 l2

theorem zero_mode_energy_zero (e : Int) (h : e = 0) :
    0 - e = 0 := by
  rw [h, Int.sub_zero]

theorem pauli_matrix_trace_zero : (1 : Int) + (-1) = 0 := rfl

theorem band_flatness_gap (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem hopping_integral_pos (t : Int) (ht : 0 < t) :
    0 < t + t :=
  Int.add_pos ht ht

theorem magnetic_flux_add (b1 b2 : Int) (h1 : 0 <= b1) (h2 : 0 <= b2) :
    0 <= b1 + b2 :=
  Int.add_nonneg h1 h2

theorem chirality_sublattice_complement (a b n : Nat) (h : a + b = n) :
    n - a = b := by
  rw [← h, Nat.add_comm a b, Nat.add_sub_cancel]

end ChiralGrapheneZeroModeCap
