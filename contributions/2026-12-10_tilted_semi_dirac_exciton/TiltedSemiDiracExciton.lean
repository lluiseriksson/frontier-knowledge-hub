namespace TiltedSemiDiracExciton

theorem dipole_bilayer_repulsive (v1 v2 : Int) (h : v2 < v1) :
    0 < 2 * v1 - 2 * v2 := by
  have hd : 0 < v1 - v2 := Int.sub_pos_of_lt h
  have h2 : (0 : Int) < 2 := Int.le.intro 1 rfl
  have hm : 0 < 2 * (v1 - v2) := Int.mul_pos h2 hd
  rw [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, ← Int.sub_eq_add_neg] at hm
  exact hm

theorem pythagorean_separation_strict (r d h : Int)
    (hr : 0 <= r) (hd : 0 < d) (heq : r * r + d * d = h * h) :
    r * r < h * h := by
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  have _hr := hr
  have hlt : r * r + 0 < r * r + d * d := Int.add_lt_add_left hd2 (r * r)
  rw [Int.add_zero, heq] at hlt
  exact hlt

theorem scattering_momentum_conserved (q1 q2 q3 : Int) :
    q1 + q2 = q3 + (q1 + q2 - q3) := by
  rw [Int.add_comm q3 (q1 + q2 - q3), Int.sub_add_cancel]

theorem chemical_potential_nonneg (g n : Int) (hg : 0 <= g) (hn : 0 <= n) :
    0 <= g * n :=
  Int.mul_nonneg hg hn

theorem turning_point_twice_mu (g n u : Int) (h : 2 * (g * n) = u) :
    u - 2 * (g * n) = 0 := by
  rw [h, Int.sub_self]

theorem dispersion_lower_bound (e0 cm q : Int) (hcm : 0 <= cm) :
    e0 <= e0 + cm * (q * q) := by
  have hq : 0 <= q * q := by
    match Int.le_total 0 q with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hcm hq)

theorem kinetic_com_energy_split (q1 q2 : Int) :
    (q1 + q2) * (q1 + q2) = q1 * q1 + 2 * (q1 * q2) + q2 * q2 := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm q2 q1, Int.two_mul]
  ac_rfl

theorem effective_mass_positive (m : Int) (hm : 0 < m) :
    0 < 2 * m :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hm

theorem tilted_band_gap_monotone (e1 e2 d : Int) (h : e1 <= e2) :
    e1 + d <= e2 + d :=
  Int.add_le_add_right h d

theorem boson_occupation_nonneg (n : Nat) :
    0 <= n :=
  Nat.zero_le n

theorem pair_channel_symmetry (q1 q2 : Int) :
    q1 * q2 = q2 * q1 :=
  Int.mul_comm q1 q2

theorem layer_distance_pos (d : Int) (hd : 0 < d) :
    0 < d * d :=
  Int.mul_pos hd hd

theorem exciton_density_add (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem superfluid_stiffness_nonneg (rho : Int) (hr : 0 <= rho) :
    0 <= rho + rho :=
  Int.add_nonneg hr hr

theorem double_well_symmetry (x : Int) :
    (-x) * (-x) = x * x :=
  Int.neg_mul_neg x x

theorem wkb_phase_integral_bound (p1 p2 : Int) (h : p1 <= p2) :
    0 <= p2 - p1 :=
  Int.sub_nonneg_of_le h

theorem interaction_length_shift (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem one_dim_chain_sites_pos (l : Nat) :
    0 < l + 1 :=
  Nat.succ_pos l

theorem zero_tilt_recover : (0 : Int) * 1 = 0 := rfl

theorem potential_diff_self (v : Int) :
    v - v = 0 :=
  Int.sub_self v

end TiltedSemiDiracExciton
