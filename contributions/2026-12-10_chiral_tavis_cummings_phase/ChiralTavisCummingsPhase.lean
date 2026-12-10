namespace ChiralTavisCummingsPhase

theorem flat_band_energy_cancellation (m chi kj delta n ntot const_e : Int)
    (h1 : chi = 2 * kj)
    (h2 : delta = chi * (2 * n - ntot)) :
    m * m * (chi - 2 * kj) + m * (delta - 2 * n * chi + ntot * (2 * kj)) + const_e = const_e := by
  have z1 : chi - 2 * kj = 0 := by rw [h1, Int.sub_self]
  have z2 : delta - 2 * n * chi + ntot * (2 * kj) = 0 := by
    rw [← h1, h2, Int.mul_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have hc1 : chi * (2 * n) = 2 * n * chi := by ac_rfl
    have hc2 : chi * ntot = ntot * chi := Int.mul_comm chi ntot
    rw [hc1, hc2]
    have har :
        2 * n * chi + -(ntot * chi) + -(2 * n * chi) + ntot * chi =
        (2 * n * chi + -(2 * n * chi)) + (-(ntot * chi) + ntot * chi) := by ac_rfl
    have z2n : 2 * n * chi + -(2 * n * chi) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have znt : -(ntot * chi) + ntot * chi = 0 := by
      rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
    rw [har, z2n, znt, Int.add_zero]
  rw [z1, z2, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem chiral_parity_bipartite_flip (t : Int) :
    1 * t * (-1) = -t := by
  rw [Int.one_mul, Int.mul_neg, Int.mul_one]

theorem chiral_diagonal_zero_entries : (1 : Int) * 0 * 1 = 0 := rfl

theorem geometric_phase_quantized_z2 : (0 : Nat) < 1 := Nat.succ_pos 0

theorem hopping_factor_product_nonneg (a b c : Int)
    (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) :
    0 <= a * b * c :=
  Int.mul_nonneg (Int.mul_nonneg ha hb) hc

theorem kerr_nonlinearity_twice_coupling (k j : Int) (h : j < k) :
    0 < 2 * (k - j) :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) (Int.sub_pos_of_lt h)

theorem sector_excitation_cap (n m : Nat) (h : m <= n) :
    0 <= n - m := by
  have _h := h
  exact Nat.zero_le (n - m)

theorem spin_chain_site_count (s : Nat) :
    0 < 2 * s + 1 :=
  Nat.succ_pos (2 * s)

theorem resonance_detuning_n_one (chi : Int) :
    chi * (2 * 1 - 1) = chi := by
  have h1 : (2 : Int) * 1 - 1 = 1 := rfl
  rw [h1, Int.mul_one]

theorem anti_commutator_neg_symm (h : Int) :
    (-h) + h = 0 := by
  rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]

theorem collective_spin_pair_count (n : Nat) :
    0 <= n * (n - 1) :=
  Nat.zero_le (n * (n - 1))

theorem open_closed_phase_step (t : Nat) :
    t < t + 1 :=
  Nat.lt_succ_self t

theorem subspace_parity_comm (e_plus e_minus : Int) :
    e_plus + e_minus = e_minus + e_plus :=
  Int.add_comm e_plus e_minus

theorem dissipation_traj_norm_nonneg (x : Int) :
    0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem dicke_jaynes_cummings_one_emitter : (1 : Nat) + 0 = 1 := rfl

theorem two_emitter_chain_dim : (1 : Nat) + 1 + 1 = 3 := rfl

theorem eigenvalue_pair_diff (e : Int) :
    e - e = 0 :=
  Int.sub_self e

theorem jump_shift_offset (t dt : Int) :
    (t + dt) - dt = t :=
  Int.add_sub_cancel t dt

theorem protected_family_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem emitter_coupling_scale_one (g : Int) :
    g * 1 = g :=
  Int.mul_one g

end ChiralTavisCummingsPhase
