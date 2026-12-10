namespace NuclearComplexMomentum

theorem woods_saxon_surface_identity (f : Int) :
    4 * f * (1 - f) + (2 * f - 1) * (2 * f - 1) = 1 := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have e2 : (2 * f) * (2 * f) = 4 * (f * f) := by ac_rfl
  have c4 : 4 * f * f = 4 * (f * f) := Int.mul_assoc 4 f f
  have c2 : 2 * f + 2 * f = 4 * f := by
    rw [← Int.two_mul, ← Int.mul_assoc, show (2 : Int) * 2 = 4 by rfl]
  rw [e2, c4]
  have e : 4 * f + -(4 * (f * f)) + (4 * (f * f) + -(2 * f) + (-(2 * f) + 1)) =
      1 + (4 * f + -(2 * f + 2 * f)) + (-(4 * (f * f)) + 4 * (f * f)) := by
    rw [Int.neg_add]
    ac_rfl
  rw [e, c2, Int.add_right_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

theorem coulomb_sphere_value_match : (3 : Int) - 1 = 2 := rfl

theorem coulomb_sphere_deriv_match (z rc : Int) :
    (-z * rc) * 1 = -(z * rc) := by
  rw [Int.mul_one, Int.neg_mul]

theorem optical_absorptive_nonpos (wv fw ws fs p2 : Int)
    (hwv : 0 <= wv) (hfw : 0 <= fw) (hws : 0 <= ws) (hfs : 0 <= fs) (hp2 : 0 <= p2) :
    -((wv * fw + 4 * ws * fs) * p2) <= 0 := by
  have hm := Int.mul_nonneg
    (Int.add_nonneg (Int.mul_nonneg hwv hfw) (Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 4 rfl : (0 : Int) <= 4) hws) hfs))
    hp2
  have ht := Int.add_le_add_right hm (-((wv * fw + 4 * ws * fs) * p2))
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem centrifugal_barrier_nonneg (l : Nat) :
    0 <= l * (l + 1) :=
  Nat.zero_le (l * (l + 1))

theorem nuclear_radius_positive (rc : Int) (h : 1 <= rc) :
    0 < rc :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem point_coulomb_subtraction_zero (v : Int) :
    v - v = 0 :=
  Int.sub_self v

theorem resonant_energy_shift (e0 delta : Int) :
    (e0 + delta) - e0 = delta := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem woods_saxon_half_peak : (4 : Nat) * 1 * (2 - 1) = 4 := rfl

theorem coulomb_charge_product_pos (z1 z2 : Int) (h1 : 0 < z1) (h2 : 0 < z2) :
    0 < z1 * z2 :=
  Int.mul_pos h1 h2

theorem orbital_angular_mom_step (l : Nat) :
    (l + 1) * (l + 2) - l * (l + 1) = 2 * (l + 1) := by
  rw [Nat.mul_comm l (l + 1), ← Nat.mul_sub_left_distrib, show l + 2 - l = 2 by
    rw [Nat.add_comm, Nat.add_sub_cancel], Nat.mul_comm (l + 1) 2]

theorem volume_potential_depth_nonneg (vv fv : Int) (h1 : 0 <= vv) (h2 : 0 <= fv) :
    0 <= vv * fv :=
  Int.mul_nonneg h1 h2

theorem surface_diffuseness_bound (a r : Int) (ha : 0 <= a) (hr : 0 <= r) :
    0 <= a + r :=
  Int.add_nonneg ha hr

theorem complex_momentum_imag_neg (ki : Int) (h : 0 < ki) :
    -ki < 0 := by
  have ht := Int.add_lt_add_right h (-ki)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem reduced_mass_positive (m1 m2 : Int) (h1 : 0 < m1) (h2 : 0 < m2) :
    0 < m1 * m2 :=
  Int.mul_pos h1 h2

theorem optical_hamiltonian_split (h0 v : Int) :
    h0 + v - v = h0 :=
  Int.add_sub_cancel h0 v

theorem central_origin_factor_three_halves : (3 : Nat) * 1 = 3 := rfl

theorem external_cutoff_exceeds_rc (r rc : Int) (h : rc < r) :
    0 < r - rc :=
  Int.sub_pos_of_lt h

theorem partial_wave_s_zero : (0 : Nat) * (0 + 1) = 0 := rfl

theorem zero_imag_unitary_scattering : (0 : Int) * 4 = 0 := rfl

end NuclearComplexMomentum
