namespace SurisTetronLuminescence

theorem chevy_norm_complement (phi2 f2 : Int) (h : phi2 + f2 = 1) :
    1 - phi2 = f2 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem secular_suris_root_check :
    (-1 : Int) * (-1 - 3) = 2 * 2 := rfl

theorem electron_hole_kinetic_gap (p q : Int)
    (hq : 0 <= q) (hpq : q < p) :
    0 < p * p - q * q := by
  have hdiff : 0 < p - q := Int.sub_pos_of_lt hpq
  have hp : 0 < p := Int.lt_of_le_of_lt hq hpq
  have hsum : 0 < p + q := Int.lt_of_lt_of_le hp (by
    have t := Int.add_le_add_left hq p
    rw [Int.add_zero] at t
    exact t)
  have hprod : 0 < (p - q) * (p + q) := Int.mul_pos hdiff hsum
  have eid : (p - q) * (p + q) = p * p - q * q := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
    simp only [Int.neg_mul]
    have c : -(q * p) + p * q = 0 := by rw [Int.mul_comm q p, Int.add_left_neg]
    have e : p * p + -(q * p) + (p * q + -(q * q)) = p * p + -(q * q) + (-(q * p) + p * q) := by ac_rfl
    rw [e, c, Int.add_zero]
  rw [← eid]
  exact hprod

theorem auxiliary_sum_conservation (phi s1 s2 : Int) :
    (phi + s1) + (phi + s2) - 2 * phi = s1 + s2 := by
  rw [Int.two_mul phi, Int.sub_eq_add_neg, Int.neg_add]
  have e : phi + s1 + (phi + s2) + (-phi + -phi) =
      (s1 + s2) + (phi + -phi) + (phi + -phi) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem exciton_mass_pos (m : Int) (hm : 1 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hm

theorem fermi_sea_momentum_order (q pf p : Int) (h1 : q < pf) (h2 : pf < p) :
    q < p :=
  Int.lt_trans h1 h2

theorem dispersion_center_mass_nonneg (invM kpq : Int) (hm : 0 <= invM) :
    0 <= invM * (kpq * kpq) := by
  have hsq : 0 <= kpq * kpq := by
    match Int.le_total 0 kpq with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -kpq := by
        have ht := Int.add_le_add_right h (-kpq)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-kpq) * (-kpq) = kpq * kpq := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg hm hsq

theorem tetron_binding_below_exciton (eb ex : Int) (h : eb < ex) :
    0 < ex - eb :=
  Int.sub_pos_of_lt h

theorem spin_triplet_singlet_split (j : Int) (hj : 0 <= j) :
    0 <= j + 0 := by
  rw [Int.add_zero]
  exact hj

theorem luminescence_photon_energy_pos (hw : Int) (h : 1 <= hw) :
    0 < hw :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem two_channel_coupling_sym (u1 u2 : Int) (h : u1 = u2) :
    u1 - u2 = 0 := by
  rw [h, Int.sub_self]

theorem fermi_pressure_nonneg (pf : Int) (h : 0 <= pf) :
    0 <= pf * pf :=
  Int.mul_nonneg h h

theorem wavevector_conservation (k p q : Int) :
    k - p + q + (p - q) = k := by
  simp only [Int.sub_eq_add_neg]
  have e : k + -p + q + (p + -q) = k + (-p + p) + (q + -q) := by ac_rfl
  rw [e, Int.add_left_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem oscillator_strength_nonneg (d : Int) (hd : 0 <= d) :
    0 <= d * d :=
  Int.mul_nonneg hd hd

theorem temperature_boltzmann_gap (e1 e2 : Int) (h : e1 <= e2) :
    0 <= e2 - e1 :=
  Int.sub_nonneg_of_le h

theorem chevy_phi_f_ratio_five : (4 : Nat) + 1 = 5 := rfl

theorem recoil_gap_sum_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem normalized_ground_state_one : (1 : Int) * 1 = 1 := rfl

theorem hole_occupation_complement (n : Int) (h : 0 <= n) (h1 : n <= 1) :
    0 <= n * (1 - n) :=
  Int.mul_nonneg h (Int.sub_nonneg_of_le h1)

theorem zero_coupling_decoupled : (0 : Int) * 3 = 0 := rfl

end SurisTetronLuminescence
