namespace QuasiparticleNqsSpectroscopy

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem gram_norm_nonneg (a b c d : Int) :
    0 <= (a * a + b * b) + (c * c + d * d) :=
  Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg a) (int_sq_nonneg b))
    (Int.add_nonneg (int_sq_nonneg c) (int_sq_nonneg d))

theorem rayleigh_variational_lower (e0 num den : Int)
    (h : e0 * den <= num) :
    0 <= num - e0 * den :=
  Int.sub_nonneg_of_le h

theorem rayleigh_variational_upper (num den emax : Int)
    (h : num <= emax * den) :
    0 <= emax * den - num :=
  Int.sub_nonneg_of_le h

theorem spectral_gap_nonneg (e0 e1 : Int) (h : e0 <= e1) :
    0 <= e1 - e0 :=
  Int.sub_nonneg_of_le h

theorem spectral_gap_monotone (e0 e1 e2 : Int) (h12 : e1 <= e2) :
    e1 - e0 <= e2 - e0 :=
  Int.sub_le_sub_right h12 e0

theorem gevp_residual_zero (hb eb : Int) (h : hb = eb) :
    hb - eb = 0 := by
  rw [h, Int.sub_self]

theorem mean_field_additivity (a d1 d2 : Int) :
    a + (d1 + d2) = (a + d1) + d2 :=
  (Int.add_assoc a d1 d2).symm

theorem tangent_superposition (c1 c2 v1 v2 : Int) :
    c1 * v1 + c2 * v2 = c2 * v2 + c1 * v1 :=
  Int.add_comm (c1 * v1) (c2 * v2)

theorem lattice_site_count_pos (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem overlap_diagonal_nonneg (v : Int) :
    0 <= v * v :=
  int_sq_nonneg v

theorem excitation_energy_shift (e0 de : Int) (h0 : 0 <= e0) (hd : 0 <= de) :
    0 <= e0 + de :=
  Int.add_nonneg h0 hd

theorem tensor_bond_product_pos (d1 d2 : Nat) :
    0 < (d1 + 1) * (d2 + 1) :=
  Nat.mul_pos (Nat.succ_pos d1) (Nat.succ_pos d2)

theorem bloch_momentum_sum (k1 k2 : Int) :
    k1 + k2 = k2 + k1 :=
  Int.add_comm k1 k2

theorem variational_bounds_squeeze (e0 emax num den : Int)
    (h1 : e0 * den <= num) (h2 : num <= emax * den) :
    e0 * den <= emax * den :=
  Int.le_trans h1 h2

theorem diagonal_hamiltonian_dominates (h0 de : Int) (h : 0 <= de) :
    h0 <= h0 + de :=
  Int.le_add_of_nonneg_right h

theorem string_trace_multiplicative (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a * b :=
  Int.mul_nonneg ha hb

theorem fourier_phase_square_one : (1 : Int) * 1 + (-1 : Int) * (-1) = 2 := rfl

theorem sample_weight_inv_identity (n : Nat) :
    n + 0 = n :=
  Nat.add_zero n

theorem dispersion_symmetry_pair (e : Int) :
    e - e = 0 :=
  Int.sub_self e

end QuasiparticleNqsSpectroscopy
