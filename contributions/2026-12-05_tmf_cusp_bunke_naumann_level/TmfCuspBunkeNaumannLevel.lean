namespace TmfCuspBunkeNaumannLevel

theorem t01_product_stem_8k_plus3 (k1 k2 : Nat) :
    (8 * k1 + 1) + (8 * k2 + 2) = 8 * (k1 + k2) + 3 := by
  calc (8 * k1 + 1) + (8 * k2 + 2)
      = ((8 * k1 + 1) + 8 * k2) + 2 := (Nat.add_assoc (8 * k1 + 1) (8 * k2) 2).symm
    _ = (8 * k1 + (1 + 8 * k2)) + 2 := by rw [Nat.add_assoc (8 * k1) 1 (8 * k2)]
    _ = (8 * k1 + (8 * k2 + 1)) + 2 := by rw [Nat.add_comm 1 (8 * k2)]
    _ = ((8 * k1 + 8 * k2) + 1) + 2 := by rw [← Nat.add_assoc (8 * k1) (8 * k2) 1]
    _ = (8 * k1 + 8 * k2) + 3 := Nat.add_assoc (8 * k1 + 8 * k2) 1 2
    _ = 8 * (k1 + k2) + 3 := by rw [Nat.mul_add]

theorem t02_delta_sq_stem : 2 * 24 = 48 := by rfl

theorem t03_delta_weight : 2 * 12 = 24 := by rfl

theorem t04_period_8k_mod48 (m : Nat) : 8 * (6 * m) + 3 = 48 * m + 3 := by
  rw [← Nat.mul_assoc 8 6 m]

theorem t05_stem_mod48_tor (m : Nat) : (48 * m + 3) % 48 = 3 := by
  rw [Nat.add_comm (48 * m) 3, Nat.add_mul_mod_self_left 3 48 m]

theorem t06_stem_mod48_vanish11 (m : Nat) : (48 * m + 11) % 48 = 11 := by
  rw [Nat.add_comm (48 * m) 11, Nat.add_mul_mod_self_left 11 48 m]

theorem t07_stem_mod48_vanish19 (m : Nat) : (48 * m + 19) % 48 = 19 := by
  rw [Nat.add_comm (48 * m) 19, Nat.add_mul_mod_self_left 19 48 m]

theorem t08_stem_mod48_vanish27 (m : Nat) : (48 * m + 27) % 48 = 27 := by
  rw [Nat.add_comm (48 * m) 27, Nat.add_mul_mod_self_left 27 48 m]

theorem t09_stem_mod48_vanish35 (m : Nat) : (48 * m + 35) % 48 = 35 := by
  rw [Nat.add_comm (48 * m) 35, Nat.add_mul_mod_self_left 35 48 m]

theorem t10_stem_mod48_vanish43 (m : Nat) : (48 * m + 43) % 48 = 43 := by
  rw [Nat.add_comm (48 * m) 43, Nat.add_mul_mod_self_left 43 48 m]

theorem t11_eisenstein_p3_const : (3 * 1 - 1) / 2 = 1 := by rfl

theorem t12_eisenstein_e2_q1 : (3 * 0 - (-24)) / 2 = 12 := by rfl

theorem t13_e2_mod24_shift (c : Int) : (1 + 24 * c) - 1 = 24 * c := by
  rw [Int.add_comm 1 (24 * c), Int.add_sub_cancel]

theorem t14_nu_order_two : (2 : Nat) % 2 = 0 := by rfl

theorem t15_ko_deg4_bott_factor : 4 * 1 = 4 := by rfl

theorem t16_cusp_prime_charts : (1 : Nat) + 1 = 2 := by rfl

theorem t17_tau2_val : (-24 : Int) + 24 = 0 := by rfl

theorem t18_e2_delta_sq_weight (m : Nat) : 2 + 24 * m = 2 * (1 + 12 * m) := by
  rw [Nat.mul_add 2 1 (12 * m), ← Nat.mul_assoc 2 12 m]

theorem t19_stem_mod8_prod (k1 k2 : Nat) :
    ((8 * k1 + 1) + (8 * k2 + 2)) % 8 = 3 := by
  rw [t01_product_stem_8k_plus3 k1 k2, Nat.add_comm (8 * (k1 + k2)) 3,
      Nat.add_mul_mod_self_left 3 8 (k1 + k2)]

theorem t20_level_nontrivial_ge2 (N : Nat) (h : 1 < N) : 2 ≤ N := h

end TmfCuspBunkeNaumannLevel
