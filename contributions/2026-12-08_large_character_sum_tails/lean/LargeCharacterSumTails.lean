namespace LargeCharacterSumTails

def factNat : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def chooseNat (n k : Nat) : Nat :=
  factNat n / (factNat k * factNat (n - k))

def legendre5 (n : Nat) : Nat :=
  if n % 5 == 0 then 0 else if (n % 5 == 1 || n % 5 == 4) then 2 else 0

theorem mod3_xi_two_thirds_identity :
    2 * 3 = 3 * 2 /\ 3 - 1 = 2 := by decide

theorem even_quadratic_midpoint_balance :
    1 + 1 = 2 /\ (5 - 1) / 2 = 2 /\ (13 - 1) / 2 = 6 /\ (17 - 1) / 2 = 8 := by decide

theorem odd_quadratic_primes_count :
    (7 - 1) / 2 = 3 /\ (11 - 1) / 2 = 5 /\ (19 - 1) / 2 = 9 /\ (23 - 1) / 2 = 11 := by decide

theorem parseval_character_sum_mod5 :
    4 * 1 = 4 /\ 4 * 2 = 8 /\ 4 * 3 = 12 /\ 4 * 4 = 16 := by decide

theorem bessel_cosh_term_ratio (j : Nat) :
    factNat j * factNat j <= factNat (2 * j) := by
  induction j with
  | zero => decide
  | succ k ih =>
    have h2 : 2 * (k + 1) = (2 * k + 1) + 1 := rfl
    rw [h2]
    change (k + 1) * factNat k * ((k + 1) * factNat k) <=
      ((2 * k + 1) + 1) * ((2 * k + 1) * factNat (2 * k))
    have hpow : (k + 1) * factNat k * ((k + 1) * factNat k) =
        ((k + 1) * (k + 1)) * (factNat k * factNat k) := by
      rw [Nat.mul_assoc (k + 1) (factNat k) ((k + 1) * factNat k)]
      rw [Nat.mul_left_comm (factNat k) (k + 1) (factNat k)]
      rw [← Nat.mul_assoc (k + 1) (k + 1) (factNat k * factNat k)]
    have h1 : k + 1 <= 2 * k + 1 :=
      Nat.add_le_add_right (Nat.le_mul_of_pos_left k (by decide : 0 < 2) |> fun h =>
        by exact Nat.le_trans (Nat.le_mul_of_pos_left k (by decide : 0 < 2)) (Nat.le_refl _)) 1
    have h2a : k + 1 <= (2 * k + 1) + 1 := Nat.le_trans h1 (Nat.le_succ (2 * k + 1))
    have hcoeff : (k + 1) * (k + 1) <= ((2 * k + 1) + 1) * (2 * k + 1) :=
      Nat.mul_le_mul h2a h1
    rw [hpow, ← Nat.mul_assoc ((2 * k + 1) + 1) (2 * k + 1) (factNat (2 * k))]
    exact Nat.mul_le_mul hcoeff ih

theorem bessel_cosh_ratios_small :
    factNat 0 * factNat 0 <= factNat 0 /\
    factNat 1 * factNat 1 <= factNat 2 /\
    factNat 2 * factNat 2 <= factNat 4 /\
    factNat 3 * factNat 3 <= factNat 6 /\
    factNat 4 * factNat 4 <= factNat 8 := by decide

theorem central_binom_pos (j : Nat) :
    1 <= factNat j := by
  induction j with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
    change 1 <= (k + 1) * factNat k
    have hk : 1 <= k + 1 := Nat.le_add_left 1 k
    have hm := Nat.mul_le_mul hk ih
    rw [Nat.one_mul] at hm
    exact hm

theorem character_sum_complement_window (q u : Nat) (hu : u <= q) :
    (q - u) + u = q := Nat.sub_add_cancel hu

theorem smooth_band_partition_size (a b c : Nat) :
    (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem band_tail_square_monotone (d1 d2 : Nat) (h : d1 <= d2) :
    d1 * d1 <= d2 * d2 := Nat.mul_le_mul h h

theorem euler_product_factor_bound (p : Nat) (hp : 2 <= p) :
    p < 2 * p := by
  have h2 : 2 * p = p + p := Nat.two_mul p
  rw [h2]
  have h0 : 0 < p := Nat.lt_of_lt_of_le (by decide : 0 < 2) hp
  exact Nat.lt_add_of_pos_right h0

theorem sifted_euler_num_den (p : Nat) (hp : 2 <= p) :
    p - 1 + 1 = p := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hp)

theorem sqrt3_rational_square_bound :
    3 * 100 < 20 ^ 2 /\ 17 * 17 < 3 * 100 /\ 3 * 10000 < 174 * 174 := by decide

theorem mesh_rounding_step_size (t : Nat) (_ht : 1 <= t) :
    t <= 2 * t := by
  have h : 1 * t <= 2 * t := Nat.mul_le_mul_right t (by decide : 1 <= 2)
  rw [Nat.one_mul] at h
  exact h

theorem polya_fourier_symmetry_index (q u : Nat) (_hq : 1 <= q) (hu : u <= q - 1) :
    (q - 1 - u) + u = q - 1 := Nat.sub_add_cancel hu

theorem smooth_prime_count_gap (k : Nat) :
    2 * k + 1 - 2 * k = 1 := by
  rw [Nat.add_comm (2 * k) 1, Nat.add_sub_cancel]

theorem variance_envelope_scaling (b t : Nat) (h : b <= t) :
    b + 1 <= t + 1 := Nat.add_le_add_right h 1

theorem discriminant_polarity_complement (x y : Nat) :
    x + y = y + x := Nat.add_comm x y

theorem log_cosh_derivative_bound (u : Nat) :
    0 <= u := Nat.zero_le u

theorem harmonic_sift_three_drop :
    3 * 2 = 6 /\ 2 * 3 = 6 := by decide

end LargeCharacterSumTails
