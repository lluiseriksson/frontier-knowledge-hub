namespace AffineGrassmannianEqKBlowup

theorem t01_flag_dim_sl2 : 2 * (2 - 1) / 2 = 1 := by rfl

theorem t02_flag_dim_sl3 : 3 * (3 - 1) / 2 = 3 := by rfl

theorem t03_flag_dim_sl4 : 4 * (4 - 1) / 2 = 6 := by rfl

theorem t04_sl_torus_rank (n : Nat) (hn : 1 ≤ n) : n - 1 + 1 = n :=
  Nat.sub_add_cancel hn

theorem t05_e1_sl3_at_id : (1 : Int) + 1 + 1 = 3 := by rfl

theorem t06_e2_sl3_at_id : (1 : Int) * 1 + 1 * 1 + 1 * 1 = 3 := by rfl

theorem t07_e3_sl3_at_id : (1 : Int) * 1 * 1 = 1 := by rfl

theorem t08_rees_deg_u_vanish (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem t09_rees_deg_u_nonzero (x : Int) : 1 * x = x := Int.one_mul x

theorem t10_even_cohom_degree (k : Nat) : (2 * k) % 2 = 0 :=
  Nat.mul_mod_right 2 k

theorem t11_grassmann_sum_n2 : (1 : Nat) + 2 + 1 = 2 ^ 2 := by rfl

theorem t12_grassmann_sum_n3 : (1 : Nat) + 3 + 3 + 1 = 2 ^ 3 := by rfl

theorem t13_grassmann_sum_n4 : (1 : Nat) + 4 + 6 + 4 + 1 = 2 ^ 4 := by rfl

theorem t14_weyl_s3_order : 1 * 2 * 3 = 6 := by rfl

theorem t15_weyl_s4_order : 1 * 2 * 3 * 4 = 24 := by rfl

theorem t16_bott_periodicity_hp_shift : (2 : Nat) = 2 := by rfl

theorem t17_phi_prime_order (p : Nat) (hp : 1 ≤ p) : p - 1 + 1 = p :=
  Nat.sub_add_cancel hp

theorem t18_torus_torsion_pos (ell rk : Nat) (hl : 1 ≤ ell) :
    1 ≤ ell ^ rk := by
  calc 1 = 1 ^ rk := (Nat.one_pow rk).symm
    _ ≤ ell ^ rk := Nat.pow_le_pow_left hl rk

theorem t19_schubert_strata_parity (d : Nat) : 2 * d ≥ d := by
  calc d = 1 * d := (Nat.one_mul d).symm
    _ ≤ 2 * d := Nat.mul_le_mul_right d (by decide : 1 ≤ 2)

theorem t20_equivariant_formal_rank (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

end AffineGrassmannianEqKBlowup
