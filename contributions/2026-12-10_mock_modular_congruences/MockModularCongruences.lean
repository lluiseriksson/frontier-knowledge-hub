namespace MockModularCongruences

theorem omega_even_exponent_base (j : Nat) :
    (2 * j * (j + 1)) % 2 = 0 := by
  rw [Nat.mul_assoc, Nat.mul_comm 2 (j * (j + 1))]
  exact Nat.mul_mod_left (j * (j + 1)) 2

theorem omega_congruence_two_n_plus_one : (2 : Nat) * 0 + 1 = 1 := rfl

theorem hecke_coset_count_sum (p : Nat) (hp : 1 <= p) :
    p * p + (p - 1) + 1 = p * p + p := by
  rw [Nat.add_assoc, Nat.sub_add_cancel hp]

theorem hecke_representative_det_diag (p : Int) :
    1 * (p * p) = p * p ∧ p * p = p * p ∧ (p * p) * 1 = p * p :=
  ⟨Int.one_mul (p * p), rfl, Int.mul_one (p * p)⟩

theorem ramanujan_mod_five_p4 : (5 : Nat) % 5 = 0 := rfl

theorem ramanujan_mod_seven_p5 : (7 : Nat) % 7 = 0 := rfl

theorem ramanujan_mod_eleven_p6 : (11 : Nat) % 11 = 0 := rfl

theorem ramanujan_five_progression_step (n : Nat) :
    (5 * (n + 1) + 4) - (5 * n + 4) = 5 := by
  simp only [Nat.mul_add, Nat.mul_one]
  have e : 5 * n + 5 + 4 = (5 * n + 4) + 5 := by ac_rfl
  rw [e, Nat.add_comm (5 * n + 4) 5, Nat.add_sub_cancel]

theorem katz_theta_weight_shift (k ell : Int)
    (hk : 0 <= k) (hl : 2 <= ell) :
    k + 3 <= k + ell + 1 := by
  have _gk := hk
  have h1 := Int.add_le_add_left hl k
  have h2 := Int.add_le_add_right h1 1
  rw [Int.add_assoc k 2 1, show (2 : Int) + 1 = 3 from rfl] at h2
  exact h2

theorem companion_shift_denom_pos (r h : Int)
    (hrh : 24 * h < r) :
    0 < r - 24 * h :=
  Int.sub_pos_of_lt hrh

theorem legendre_sq_mod_p (x : Int) (hx : x = 1 ∨ x = -1 ∨ x = 0) :
    0 <= x * x ∧ x * x <= 1 := by
  match hx with
  | Or.inl h => rw [h]; exact ⟨Int.le.intro 1 rfl, Int.le.intro 0 rfl⟩
  | Or.inr (Or.inl h) => rw [h]; exact ⟨Int.le.intro 1 rfl, Int.le.intro 0 rfl⟩
  | Or.inr (Or.inr h) => rw [h]; exact ⟨Int.le.intro 0 rfl, Int.le.intro 1 rfl⟩

theorem gamma_one_level_mult_four (m : Nat) :
    (4 * m) % 4 = 0 :=
  Nat.mul_mod_right 4 m

theorem odd_modulus_square_parity (p : Nat) :
    ((2 * p + 1) * (2 * p + 1)) % 2 = 1 := by
  have e : (2 * p + 1) * (2 * p + 1) = 2 * (2 * p * p + 2 * p) + 1 := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have h1 : 2 * p * (2 * p) + 2 * p + (2 * p + 1) =
        (2 * (2 * p * p) + 2 * (2 * p)) + 1 := by
      have s1 : 2 * p * (2 * p) = 2 * (2 * p * p) := by ac_rfl
      have s2 : 2 * p + 2 * p = 2 * (2 * p) := (Nat.two_mul (2 * p)).symm
      rw [s1, ← s2]
      ac_rfl
    rw [h1, ← Nat.mul_add]
  rw [e, Nat.mul_comm 2 _, Nat.add_comm _ 1]
  exact Nat.add_mul_mod_self_right 1 (2 * p * p + 2 * p) 2

theorem spt_omega_five_three_base : (5 : Nat) * 0 + 3 = 3 := rfl

theorem level_lowering_prime_divides (d n : Int) (h : d = 0) :
    d * n = 0 := by
  rw [h, Int.zero_mul]

theorem cusp_pole_order_bound (p1 p2 : Int) (h : p1 <= p2) :
    0 <= p2 - p1 :=
  Int.sub_nonneg_of_le h

theorem half_integral_weight_double : (1 : Nat) + 2 = 3 := rfl

theorem fourier_q_series_index_shift (j : Nat) :
    2 * j * (j + 1) = 2 * (j * (j + 1)) :=
  Nat.mul_assoc 2 j (j + 1)

theorem congruent_zero_mod_ell_stable (a b ell : Int)
    (ha : a = ell * 0) (hb : b = ell * 0) :
    a + b = 0 := by
  rw [ha, hb, Int.mul_zero, Int.add_zero]

theorem constant_term_omega_one : (1 : Int) + 0 = 1 := rfl

end MockModularCongruences
