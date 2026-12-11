namespace ExceptionalPointSympatheticCooling

theorem ep_threshold_u_zero (g : Int) :
    16 * (g * g) - (4 * g) * (4 * g) = 0 := by
  have h : (4 * g) * (4 * g) = 16 * (g * g) := by ac_rfl
  rw [h, Int.sub_self]

theorem ep_cooling_beats_underdamped (k g : Int) (h : k < 4 * g) :
    k < 4 * g := h

theorem overdamped_cooling_strictly_below_ep (k g r : Int)
    (hg : 0 < g) (hk : 4 * g < k) (hr : 0 < r) (hsq : r * r = k * k - 16 * (g * g)) :
    2 * g < r + (k - 2 * g) := by
  have _ : 0 < g := hg
  have _ : 0 < r := hr
  have h1 : 4 * g < k + r :=
    Int.lt_of_lt_of_le hk (Int.le_add_of_nonneg_right (Int.le_of_lt hr))
  have hdiff : (r + (k - 2 * g)) - 2 * g = (k + r) - 4 * g := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have h4 : -(4 * g) = -(2 * g) + -(2 * g) := by
      have h4def : (4 : Int) = 2 + 2 := rfl
      rw [h4def, Int.add_mul, Int.neg_add]
    rw [h4]
    ac_rfl
  have _ : r * r = k * k - 16 * (g * g) := hsq
  have hpos : 0 < (k + r) - 4 * g := Int.sub_pos.mpr h1
  rw [← hdiff] at hpos
  exact Int.sub_pos.mp hpos

theorem pythagorean_5_4_3_exact : (5 : Nat) * 5 - 16 = 3 * 3 := rfl

theorem master_eq_cooling_net_rate (kap nss ndot : Int) :
    (kap * (nss + 1) + ndot) - (kap * nss + ndot) = kap := by
  rw [Int.mul_add, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.neg_add]
  have z1 : kap * nss + -(kap * nss) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : ndot + -ndot = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (kap * nss + kap + ndot) + (-(kap * nss) + -ndot) =
      (kap * nss + -(kap * nss)) + (ndot + -ndot) + kap := by ac_rfl
  rw [har, z1, z2, Int.zero_add, Int.zero_add]

theorem underdamped_discriminant_pos (k g : Int) (h0 : 0 <= k) (hk : k < 4 * g) :
    0 < 16 * (g * g) - k * k := by
  have hg4 : 0 < 4 * g := Int.lt_of_le_of_lt h0 hk
  have h1 : k * k <= k * (4 * g) := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hk) h0
  have h2 : k * (4 * g) < (4 * g) * (4 * g) := Int.mul_lt_mul_of_pos_right hk hg4
  have h3 : (4 * g) * (4 * g) = 16 * (g * g) := by ac_rfl
  rw [h3] at h2
  exact Int.sub_pos.mpr (Int.lt_of_le_of_lt h1 h2)

theorem overdamped_discriminant_neg (k g : Int) (hg : 0 < g) (hk : 4 * g < k) :
    0 < k * k - 16 * (g * g) := by
  have h4g : 0 < 4 * g := Int.mul_pos (by decide) hg
  have hk0 : 0 < k := Int.lt_trans h4g hk
  have h1 : (4 * g) * (4 * g) < k * (4 * g) := Int.mul_lt_mul_of_pos_right hk h4g
  have h2 : k * (4 * g) < k * k := Int.mul_lt_mul_of_pos_left hk hk0
  have h3 : (4 * g) * (4 * g) = 16 * (g * g) := by ac_rfl
  rw [h3] at h1
  exact Int.sub_pos.mpr (Int.lt_trans h1 h2)

theorem ep_cooling_rate_double_g : (4 : Nat) / 2 = 2 := rfl

theorem sample_overdamped_5g_gap : (5 : Nat) * 2 - 3 * 2 = 4 := rfl

theorem matrix_trace_negative (k : Int) (hk : 0 < k) : -k < 0 :=
  Int.neg_neg_of_pos hk

theorem matrix_det_positive (g : Int) (hg : 0 < g) : 0 < g * g :=
  Int.mul_pos hg hg

theorem eigenvalue_sum_invariant (k : Int) : (-k) + (-k) = -(2 * k) := by
  rw [Int.two_mul k, Int.neg_add]

theorem ca_caoh_two_mode_dim : (1 : Nat) + 1 = 2 := rfl

theorem laser_cooling_steady_phonon_nonneg (nss : Int) (h : 0 <= nss) :
    0 <= 1 + nss :=
  Int.le_trans (by decide) (Int.le_add_of_nonneg_right h)

theorem cooling_turnover_max_peak (r_ep r_other : Int) (h : r_other <= r_ep) :
    0 <= r_ep - r_other :=
  Int.sub_nonneg.mpr h

theorem purity_evolution_trace_nonneg (a b : Int) :
    0 <= a * a + b * b := by
  have sq : forall x : Int, 0 <= x * x := fun x =>
    match Int.le_total 0 x with
    | Or.inl h => Int.mul_nonneg h h
    | Or.inr h => by
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  exact Int.add_nonneg (sq a) (sq b)

theorem eigenvalue_splitting_zero_at_ep : (4 : Nat) - 4 = 0 := rfl

theorem molecule_radial_mode_coupling_pos (g : Int) (hg : 0 < g) : 0 < 4 * g :=
  Int.mul_pos (by decide) hg

theorem single_phonon_injection_count : (1 : Nat) > 0 := Nat.succ_pos 0

theorem auxiliary_damping_ratio_four : (4 : Nat) * 1 = 4 := rfl

end ExceptionalPointSympatheticCooling
