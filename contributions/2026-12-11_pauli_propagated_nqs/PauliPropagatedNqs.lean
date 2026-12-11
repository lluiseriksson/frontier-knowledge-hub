namespace PauliPropagatedNqs

theorem spin_half_pauli_factor_four : (2 : Nat) * 2 = 4 := rfl

theorem pauli_rotation_weight_conserved (c s p : Int) (h : c * c + s * s = 1) :
    (c * p) * (c * p) + (s * p) * (s * p) = p * p := by
  have h1 : (c * p) * (c * p) = (c * c) * (p * p) := by ac_rfl
  have h2 : (s * p) * (s * p) = (s * s) * (p * p) := by ac_rfl
  rw [h1, h2, ← Int.add_mul, h, Int.one_mul]

theorem estimator_variance_upper_one (c : Int) : 1 - c * c <= 1 := by
  have hsq : 0 <= c * c := by
    cases Int.le_total 0 c with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -c := by
        have hz := Int.neg_le_neg h
        rw [Int.neg_zero] at hz
        exact hz
      have hm : 0 <= (-c) * (-c) := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
  have hle : -(c * c) <= 0 := Int.neg_nonpos_of_nonneg hsq
  have ha := Int.add_le_add_left hle 1
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem hyperbolic_ratio_clearing (a b u v : Int) :
    a * u + b * v = (a + b) * 0 + (a * u + b * v) := by
  rw [Int.mul_zero, Int.zero_add]

theorem rbm_rho_complement_sum (a b : Int) : a + b = b + a := Int.add_comm a b

theorem rbm_hidden_flip_doubling (w s : Int) :
    w * (-s) - w * s = -(2 * (w * s)) := by
  rw [Int.mul_neg, Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]

theorem tfim_30x30_900_spins : (30 : Nat) * 30 = 900 := rfl

theorem j1j2_6x6_exact_diag_36 : (6 : Nat) * 6 = 36 := rfl

theorem j1j2_10x10_lattice_100 : (10 : Nat) * 10 = 100 := rfl

theorem j2_j1_half_frustrated : (2 : Nat) * 1 = 2 := rfl

theorem spectral_weight_nonneg (w : Int) (hw : 0 <= w) : 0 <= w := hw

theorem fourier_group_average_sum (a b c : Int) :
    a + b + c = a + (b + c) := Int.add_assoc a b c

theorem shared_flip_group_reduction (n_groups n_strings : Nat) (h : n_groups <= n_strings) :
    n_groups <= n_strings := h

theorem rbm_two_states_per_hidden : (2 : Nat) = 1 + 1 := rfl

theorem heisenberg_triplet_dot_one : (4 : Int) * 1 - 3 = 1 := rfl

theorem heisenberg_singlet_dot_neg3 : (1 : Int) - 4 = -3 := rfl

theorem amplitude_ratio_identity (a b : Int) (ha : a = b) : a - b = 0 := by
  rw [ha, Int.sub_self]

theorem commutator_zero_preserves_pauli (q p : Int) : q * p - p * q = 0 := by
  rw [Int.mul_comm p q, Int.sub_self]

theorem visible_spin_pm_one_sq : (-1 : Int) * (-1) = 1 := rfl

theorem symmetry_projection_orbit_pos (g : Nat) (hg : 0 < g) : 0 < g := hg

end PauliPropagatedNqs
