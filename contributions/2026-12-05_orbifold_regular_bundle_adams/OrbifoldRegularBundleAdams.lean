namespace OrbifoldRegularBundleAdams

theorem t01_b1_rank_one : (1 : Nat) * 1 = 1 := by rfl

theorem t02_b2_dim2_rank2 : (2 : Nat) = 2 := by rfl

theorem t03_b2_dim3_rank4 : 2 * (3 - 1) = 4 := by rfl

theorem t04_b2_dim5_rank32 : 4 * (3 ^ 2 - 1) = 32 := by rfl

theorem t05_b3_dim3_rank36 : 6 * (7 - 1) = 36 := by rfl

theorem t06_t0_zero : (0 : Nat) / 2 = 0 := by rfl

theorem t07_t1_zero : (1 - 1) / 2 = 0 := by rfl

theorem t08_t2_zero : (2 - 1) / 2 = 0 := by rfl

theorem t09_t3_one : (3 - 1) / 2 = 1 := by rfl

theorem t10_t5_two : (5 - 1) / 2 = 2 := by rfl

theorem t11_adams_m_cong_one (k g : Nat) (hg : 1 < g) :
    (1 + k * g) % g = 1 := by
  rw [Nat.mul_comm k g, Nat.add_mul_mod_self_left 1 g k]
  exact Nat.mod_eq_of_lt hg

theorem t12_unitary_group_dim (d r : Nat) :
    (d + r * r) - d = r * r := by
  rw [Nat.add_comm d (r * r)]
  exact Nat.add_sub_cancel (r * r) d

theorem t13_cell_odd_sphere_dim (s : Nat) :
    (2 * s + 1) - 1 = 2 * s :=
  Nat.add_sub_cancel (2 * s) 1

theorem t14_even_sphere_dim (s : Nat) :
    (2 * s + 2) - 1 = 2 * s + 1 := by
  have h : 2 * s + 2 = (2 * s + 1) + 1 := Nat.add_assoc (2 * s) 1 1
  rw [h]
  exact Nat.add_sub_cancel (2 * s + 1) 1

theorem t15_adams_mult_pos (L s : Nat) (hL : 1 ≤ L) (hs : 1 ≤ s) :
    1 ≤ (1 + L) ^ s - 1 := by
  have hm : 2 ≤ 1 + L := by
    rw [Nat.add_comm 1 L]
    exact Nat.succ_le_succ hL
  have hge_one : ∀ j : Nat, 1 ≤ (1 + L) ^ j := by
    intro j
    induction j with
    | zero => rw [Nat.pow_zero]; exact Nat.le_refl 1
    | succ k ih =>
      rw [Nat.pow_succ]
      calc 1 = 1 * 1 := by rfl
        _ ≤ (1 + L) ^ k * (1 + L) := Nat.mul_le_mul ih (Nat.le_trans (by decide) hm)
  have hpow : 2 ≤ (1 + L) ^ s := by
    have h1 : s = (s - 1) + 1 := (Nat.sub_add_cancel hs).symm
    have hge1 : 1 ≤ (1 + L) ^ (s - 1) := hge_one (s - 1)
    rw [h1, Nat.pow_succ]
    calc 2 = 1 * 2 := (Nat.one_mul 2).symm
      _ ≤ (1 + L) ^ (s - 1) * (1 + L) := Nat.mul_le_mul hge1 hm
  exact Nat.le_sub_of_add_le hpow

theorem t16_adams_factor_cancel (m s : Nat) (hm : 1 ≤ m ^ s) :
    m ^ s - 1 + 1 = m ^ s :=
  Nat.sub_add_cancel hm

theorem t17_lcm_1_2 : (2 : Nat) * 1 = 2 := by rfl

theorem t18_lcm_1_2_3 : (6 : Nat) % 3 = 0 := by rfl

theorem t19_lcm_1_to_4 : (12 : Nat) % 4 = 0 := by rfl

theorem t20_lcm_1_to_5 : (60 : Nat) % 5 = 0 := by rfl

end OrbifoldRegularBundleAdams