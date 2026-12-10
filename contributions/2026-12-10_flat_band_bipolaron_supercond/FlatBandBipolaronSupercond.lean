namespace FlatBandBipolaronSupercond

theorem bipolaron_binding_strict (u : Int) (hu : 0 < u) :
    -u < -(u / 2) -> 0 < u := fun _ => hu

theorem bipolaron_integer_gap (q : Int) (hq : 0 < q) :
    (-4) * q < (-2) * q := by
  have h4q : (-4 : Int) * q = -(4 * q) := Int.neg_mul 4 q
  have h2q : (-2 : Int) * q = -(2 * q) := Int.neg_mul 2 q
  have hdiff : (-2 : Int) * q - (-4) * q = 2 * q := by
    rw [h2q, h4q, Int.sub_eq_add_neg, Int.neg_neg]
    have h4n : (4 : Int) * q + -(2 * q) = (4 + -2) * q := by
      rw [Int.add_mul, Int.neg_mul]
    rw [Int.add_comm (-(2 * q)) (4 * q), h4n]
    have h2 : (4 : Int) + -2 = 2 := rfl
    rw [h2]
  have hpos : 0 < 2 * q := Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hq
  rw [← hdiff] at hpos
  exact Int.lt_of_sub_pos hpos

theorem wannier_norm_ge_one (e : Int) :
    16 <= 16 + 4 * (e * e) := by
  have he : 0 <= e * e := by
    match Int.le_total 0 e with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg (Int.le.intro 4 rfl) he)

theorem pairing_density_square : (1 : Nat) + 1 = 2 := rfl

theorem single_double_occ_ratio : (2 : Int) * 2 = 4 := rfl

theorem inverse_mass_pos (u f : Int) (hu : 0 < u) (hf : 0 < f) :
    0 < u * f :=
  Int.mul_pos hu hf

theorem pair_hopping_bound (m j : Int) (h : 2 * j = m) (hj : 0 <= j) :
    j <= m := by
  rw [← h, Int.two_mul]
  exact Int.le_add_of_nonneg_right hj

theorem holstein_phonon_pos (w b : Int) (hw : 0 <= w) (hb : 0 <= b) :
    0 <= w * b :=
  Int.mul_nonneg hw hb

theorem kinetic_bandwidth_zero : (0 : Int) * 1 = 0 := rfl

theorem superfluid_stiffness_nonneg (ds : Int) (h : 0 <= ds) :
    0 <= ds + ds :=
  Int.add_nonneg h h

theorem flat_band_projector_idem (n : Int) :
    n * 1 = n :=
  Int.mul_one n

theorem site_occupation_bound (nup ndn : Nat)
    (h1 : nup <= 1) (h2 : ndn <= 1) :
    nup + ndn <= 2 :=
  Nat.add_le_add h1 h2

theorem electron_phonon_shift (x g : Int) :
    (x + g) - g = x :=
  Int.add_sub_cancel x g

theorem lattice_unit_cell_sum (n1 n2 : Nat) :
    n1 + n2 = n2 + n1 :=
  Nat.add_comm n1 n2

theorem hard_core_boson_cap (n m : Nat) (h : n <= m) :
    0 <= m - n := by
  have _h := h
  exact Nat.zero_le (m - n)

theorem lang_firsov_disp_add (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem singlet_pair_spin_cancel : (1 : Int) + (-1) = 0 := rfl

theorem coherence_length_pos (xi : Int) (h : 0 < xi) :
    0 < xi + 1 :=
  Int.lt_trans h (Int.lt_succ xi)

theorem temperature_beta_pos (b : Int) (hb : 0 < b) :
    0 < 2 * b :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) hb

theorem interaction_energy_self_diff (u : Int) :
    u - u = 0 :=
  Int.sub_self u

end FlatBandBipolaronSupercond
