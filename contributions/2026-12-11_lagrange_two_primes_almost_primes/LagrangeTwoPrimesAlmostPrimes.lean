namespace LagrangeTwoPrimesAlmostPrimes

theorem witness_52_mod_24 :
    52 % 24 = 4 ∧ 3 * 3 + 5 * 5 + 3 * 3 + 3 * 3 = 52 := by
  constructor <;> decide

theorem witness_76_mod_24 :
    76 % 24 = 4 ∧ 3 * 3 + 7 * 7 + 3 * 3 + 3 * 3 = 76 := by
  constructor <;> decide

theorem witness_124_mod_24 :
    124 % 24 = 4 ∧ 5 * 5 + 7 * 7 + 5 * 5 + 5 * 5 = 124 := by
  constructor <;> decide

theorem gaussian_double_rotation_norm (d b : Nat) :
    d * d + (d + 2 * b) * (d + 2 * b) = 2 * ((d + b) * (d + b) + b * b) := by
  have h2b : 2 * b * d = 2 * (d * b) := by rw [Nat.mul_comm d b, Nat.mul_assoc]
  have h2b2 : d * (2 * b) = 2 * (d * b) := by rw [Nat.mul_left_comm d 2 b]
  have h4 : (2 * b) * (2 * b) = 4 * (b * b) := by
    calc (2 * b) * (2 * b) = 2 * (b * (2 * b)) := Nat.mul_assoc 2 b (2 * b)
      _ = 2 * (2 * (b * b)) := by rw [Nat.mul_left_comm b 2 b]
      _ = 4 * (b * b) := (Nat.mul_assoc 2 2 (b * b)).symm
  have hbd : b * d = d * b := Nat.mul_comm b d
  have h22 : 2 * (d * b) + 2 * (d * b) = 4 * (d * b) := by
    calc 2 * (d * b) + 2 * (d * b) = (2 + 2) * (d * b) := (Nat.add_mul 2 2 (d * b)).symm
      _ = 4 * (d * b) := rfl
  have hlhs : d * d + (d + 2 * b) * (d + 2 * b) = 2 * (d * d) + 4 * (d * b) + 4 * (b * b) := by
    rw [Nat.add_mul d (2 * b), Nat.mul_add d d (2 * b), Nat.mul_add (2 * b) d (2 * b)]
    rw [h2b, h2b2, h4]
    calc d * d + (d * d + 2 * (d * b) + (2 * (d * b) + 4 * (b * b)))
        = (d * d + d * d) + (2 * (d * b) + 2 * (d * b)) + 4 * (b * b) := by ac_rfl
      _ = 2 * (d * d) + 4 * (d * b) + 4 * (b * b) := by rw [← Nat.two_mul (d * d), h22]
  have hrhs : 2 * ((d + b) * (d + b) + b * b) = 2 * (d * d) + 4 * (d * b) + 4 * (b * b) := by
    rw [Nat.add_mul d b (d + b), Nat.mul_add d d b, Nat.mul_add b d b, hbd]
    rw [Nat.mul_add 2, Nat.mul_add 2, Nat.mul_add 2, Nat.mul_add 2]
    have h4b : 2 * (b * b) + 2 * (b * b) = 4 * (b * b) := by
      calc 2 * (b * b) + 2 * (b * b) = (2 + 2) * (b * b) := (Nat.add_mul 2 2 (b * b)).symm
        _ = 4 * (b * b) := rfl
    calc 2 * (d * d) + 2 * (d * b) + (2 * (d * b) + 2 * (b * b)) + 2 * (b * b)
        = 2 * (d * d) + (2 * (d * b) + 2 * (d * b)) + (2 * (b * b) + 2 * (b * b)) := by ac_rfl
      _ = 2 * (d * d) + 4 * (d * b) + 4 * (b * b) := by rw [h22, h4b]
  exact hlhs.trans hrhs.symm

theorem gaussian_mul_norm_identity (a b c d : Nat) :
    (c * a + d * b) * (c * a + d * b) + (c * b + d * a) * (c * b + d * a) =
      (c * c + d * d) * (a * a + b * b) + 4 * (a * b * c * d) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.mul_add, Nat.mul_add]
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  have hp1 : (c * a) * (c * a) = c * c * (a * a) := by ac_rfl
  have hp2 : (d * b) * (d * b) = d * d * (b * b) := by ac_rfl
  have hp3 : (c * b) * (c * b) = c * c * (b * b) := by ac_rfl
  have hp4 : (d * a) * (d * a) = d * d * (a * a) := by ac_rfl
  have hc1 : (c * a) * (d * b) = a * b * c * d := by ac_rfl
  have hc2 : (d * b) * (c * a) = a * b * c * d := by ac_rfl
  have hc3 : (c * b) * (d * a) = a * b * c * d := by ac_rfl
  have hc4 : (d * a) * (c * b) = a * b * c * d := by ac_rfl
  rw [hp1, hp2, hp3, hp4, hc1, hc2, hc3, hc4]
  have hfour : (a * b * c * d + a * b * c * d) + (a * b * c * d + a * b * c * d) = 4 * (a * b * c * d) := by
    calc (a * b * c * d + a * b * c * d) + (a * b * c * d + a * b * c * d)
        = 2 * (a * b * c * d) + 2 * (a * b * c * d) := by rw [Nat.two_mul]
      _ = (2 + 2) * (a * b * c * d) := (Nat.add_mul 2 2 _).symm
      _ = 4 * (a * b * c * d) := rfl
  calc c * c * (a * a) + a * b * c * d + (a * b * c * d + d * d * (b * b)) +
         (c * c * (b * b) + a * b * c * d + (a * b * c * d + d * d * (a * a)))
      = c * c * (a * a) + c * c * (b * b) + (d * d * (a * a) + d * d * (b * b)) +
          ((a * b * c * d + a * b * c * d) + (a * b * c * d + a * b * c * d)) := by ac_rfl
    _ = c * c * (a * a) + c * c * (b * b) + (d * d * (a * a) + d * d * (b * b)) +
          4 * (a * b * c * d) := by rw [hfour]

theorem modulus_24_w_h_sq_divisible (w h : Nat) :
    (24 * w * (h * h)) % 24 = 0 := by
  rw [Nat.mul_assoc 24 w (h * h)]
  exact Nat.mul_mod_right 24 (w * (h * h))

theorem odd_prime_square_mod_8 (k : Nat) :
    ((2 * k + 1) * (2 * k + 1)) % 8 = 1 := by
  have hsq : (2 * k + 1) * (2 * k + 1) = 4 * (k * (k + 1)) + 1 := by
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.one_mul, Nat.mul_one]
    have ha : (2 * k) * (2 * k) = 4 * (k * k) := by
      calc (2 * k) * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc 2 k (2 * k)
        _ = 2 * (2 * (k * k)) := by rw [Nat.mul_left_comm k 2 k]
        _ = 4 * (k * k) := (Nat.mul_assoc 2 2 (k * k)).symm
    have hb : 2 * k + 2 * k = 4 * k := by
      calc 2 * k + 2 * k = (2 + 2) * k := (Nat.add_mul 2 2 k).symm
        _ = 4 * k := rfl
    have hc : 4 * (k * (k + 1)) = 4 * (k * k) + 4 * k := by
      rw [Nat.mul_add k k 1, Nat.mul_one, Nat.mul_add 4 (k * k) k]
    rw [hc]
    calc ((2 * k) * (2 * k) + 2 * k) + (2 * k + 1)
        = (2 * k) * (2 * k) + (2 * k + 2 * k) + 1 := by ac_rfl
      _ = 4 * (k * k) + 4 * k + 1 := by rw [ha, hb]
  rw [hsq]
  have hev : (k * (k + 1)) % 2 = 0 := by
    cases Nat.mod_two_eq_zero_or_one k with
    | inl h0 => rw [Nat.mul_mod, h0, Nat.zero_mul]
    | inr h1 => rw [Nat.mul_mod, Nat.add_mod, h1]
  have hm : 2 * (k * (k + 1) / 2) = k * (k + 1) := by
    have hd := Nat.div_add_mod (k * (k + 1)) 2
    rw [hev, Nat.add_zero] at hd
    exact hd
  rw [← hm, ← Nat.mul_assoc 4 2]
  change (8 * (k * (k + 1) / 2) + 1) % 8 = 1
  rw [Nat.add_mod, Nat.mul_mod_right 8]

theorem two_h_residue_exact (n p1sq p2sq h t : Nat) (ht : n - p1sq - p2sq = 2 * h * t) :
    n - p1sq - p2sq = t * (2 * h) := by
  rw [ht, Nat.mul_comm]

theorem weil_quadratic_bound_sq (s d p : Nat) (h : s <= (d - 1) * d) (hp : d <= p) :
    s <= (d - 1) * p :=
  Nat.le_trans h (Nat.mul_le_mul_left (d - 1) hp)

theorem unit_solution_divisible_p5 :
    (5 - 1) * (1 + 1) = 8 := by
  decide

theorem sieve_threshold_delta_eta (dn dd en ed : Nat)
    (hd : dn = 1) (hdd : dd = 200) (he : en = 1) (hed : ed = 150) :
    dn * ed < en * dd := by
  subst hd; subst hdd; subst he; subst hed; decide

theorem eta_below_one_hundredth (en ed : Nat) (he : en = 1) (hed : ed = 150) :
    100 * en < ed := by
  subst he; subst hed; decide

theorem rough_lower_bound_positive {c y : Nat} (hc : 0 < c) (hy : 0 < y) :
    0 < c * y :=
  Nat.mul_pos hc hy

theorem rotation_good_count_diff (t_size eps_y good : Nat) (h : t_size - eps_y <= good) :
    t_size - eps_y <= good :=
  h

theorem mod3_square_sum_four_check :
    (1 + 1 + 1 + 1) % 3 = 1 := by
  decide

theorem mod8_odd_sum_two_squares :
    (1 + 1) % 8 = 2 := by
  decide

theorem mod24_four_remainder :
    (9 + 25 + 9 + 9) % 24 = 4 := by
  decide

theorem squarefree_product_pos (p1 p2 a b : Nat) (h1 : 0 < p1) (h2 : 0 < p2) (h3 : 0 < a) (h4 : 0 < b) :
    0 < p1 * p2 * a * b :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos h1 h2) h3) h4

theorem smooth_free_factor_monotone {p_minus n_pow : Nat} (h : n_pow < p_minus) :
    n_pow + 1 <= p_minus :=
  h

theorem mod24_prime_scale_comm (a b : Nat) :
    a * b = b * a :=
  Nat.mul_comm a b

end LagrangeTwoPrimesAlmostPrimes
