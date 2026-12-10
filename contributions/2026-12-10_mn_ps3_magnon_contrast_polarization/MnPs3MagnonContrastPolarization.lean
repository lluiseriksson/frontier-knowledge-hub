namespace MnPs3MagnonContrastPolarization

theorem reversal_threshold_sign (k1 kb r : Int)
    (hk1 : k1 < 0) (hkb : 0 < kb) (h : -(k1) < (r - 1) * kb) :
    0 < k1 + (r - 1) * kb := by
  have _hk1 := hk1
  have _hkb := hkb
  have h1 := Int.add_lt_add_left h k1
  have hinv : k1 + -(k1) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [hinv] at h1
  exact h1

theorem odd_even_part_recover (kp km : Int) :
    (kp + km) + (kp - km) = 2 * kp := by
  have hkm : km + -km = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.two_mul]
  have heq : (kp + km) + (kp + -km) = (kp + kp) + (km + -km) := by ac_rfl
  rw [heq, hkm, Int.add_zero]

theorem odd_part_antisymmetric (kp km : Int) :
    (kp - km) + (km - kp) = 0 := by
  have h1 : km + -km = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h2 : kp + -kp = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-km) km (-kp), Int.add_comm (-km) km, h1, Int.zero_add]
  exact h2

theorem balance_numerator_le_abs (a b absa absb : Int)
    (ha : a <= absa) (hb : b <= absb) :
    a + b <= absa + absb :=
  Int.add_le_add ha hb

theorem sublattice_anisotropy_sum (k dk : Int) :
    (k + dk) + (k - dk) = 2 * k :=
  odd_even_part_recover k dk

theorem sublattice_anisotropy_diff (k dk : Int) :
    (k + dk) - (k - dk) = 2 * dk := by
  have hk : k + -k = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.two_mul]
  have heq : (k + dk) + (-k + dk) = (dk + dk) + (k + -k) := by ac_rfl
  rw [heq, hk, Int.add_zero]

theorem zeeman_shift_linear (s dk : Int) (hs : 0 <= s) (hd : 0 <= dk) :
    0 <= 2 * s * dk :=
  Int.mul_nonneg (Int.mul_nonneg (Int.le.intro 2 rfl) hs) hd

theorem thermal_weight_nonneg (e nb : Int) (he : 0 <= e) (hnb : 0 <= nb) :
    0 <= e * nb * (1 + nb) :=
  Int.mul_nonneg (Int.mul_nonneg he hnb) (Int.add_nonneg (Int.le.intro 1 rfl) hnb)

theorem honeycomb_lattice_balance :
    ((1 : Int) + (-1)) + 0 = 0 := rfl

theorem angular_cos_sin_weight (c2 s2 : Int) (h : c2 + s2 = 1) :
    1 - c2 = s2 := by
  rw [← h, Int.add_comm c2 s2, Int.add_sub_cancel]

theorem gaussian_weight_floor (r : Int) (h : 1 <= r) :
    0 <= r - 1 :=
  Int.sub_nonneg_of_le h

theorem dos_difference_shift (d1 d2 : Int) (h : d2 <= d1) :
    0 <= d1 - d2 :=
  Int.sub_nonneg_of_le h

theorem spin_projection_sq_nonneg (u : Int) :
    0 <= u * u := by
  match Int.le_total 0 u with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem polarization_denom_pos (a1 a2 : Int) (h1 : 0 < a1) (h2 : 0 <= a2) :
    0 < a1 + a2 :=
  Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem magnon_band_count : (1 : Nat) + 1 = 2 := rfl

theorem contrast_ratio_monotone (r1 r2 kb : Int) (hk : 0 <= kb) (h : r1 <= r2) :
    r1 * kb <= r2 * kb :=
  Int.mul_le_mul_of_nonneg_right h hk

theorem exchange_coupling_symm (j1 j2 : Int) :
    j1 + j2 = j2 + j1 :=
  Int.add_comm j1 j2

theorem lifetime_positivity (t : Int) (ht : 0 < t) :
    0 < t + t :=
  Int.add_pos ht ht

theorem bilayer_mode_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem zero_dK_zero_polarization (k : Int) :
    k - k = 0 :=
  Int.sub_self k

end MnPs3MagnonContrastPolarization
