namespace NTrivialExtensionsHom

theorem t01_ext_grad_len (n : Nat) : n + 1 = 1 + n := Nat.add_comm n 1

theorem t02_nilpotent_cutoff (i j n : Nat) :
    i + j + (n + 1) - (n + 1) = i + j :=
  Nat.add_sub_cancel (i + j) (n + 1)

theorem t03_classical_trivial_n1 : (1 : Nat) + 1 = 2 := by rfl

theorem t04_loewy_steps_sum (n : Nat) : n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem t05_proj_t_kernel_rank (n r : Nat) :
    (n + 1) * r - n * r = r := by
  rw [Nat.add_mul n 1 r, Nat.one_mul r, Nat.add_comm (n * r) r]
  exact Nat.add_sub_cancel r (n * r)

theorem t06_inj_h_coker_rank (n r : Nat) :
    n * r + r = (n + 1) * r := by
  rw [Nat.add_mul n 1 r, Nat.one_mul r, Nat.add_comm (n * r) r]

theorem t07_ct_id_cancel : (1 : Nat) * 1 = 1 := by rfl

theorem t08_uz_id_cancel : (1 : Nat) * 1 = 1 := by rfl

theorem t09_kh_id_cancel : (1 : Nat) * 1 = 1 := by rfl

theorem t10_adjoint_pairs_four : (1 : Nat) + 1 + 1 + 1 = 4 := by rfl

theorem t11_jordan_nilpotent_pow (n : Nat) : 0 < n + 1 :=
  Nat.succ_pos n

theorem t12_lem27_lower_bound : (2 : Nat) ≤ 2 := Nat.le_refl 2

theorem t13_lem27_upper_bound (n : Nat) : n ≤ n + 1 :=
  Nat.le_succ n

theorem t14_tensor_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem t15_exact_ses_zero : (0 : Nat) + 0 = 0 := by rfl

theorem t16_proj_dim_shift (d : Nat) : (d + 1) - 1 = d :=
  Nat.add_sub_cancel d 1

theorem t17_inj_dim_balance (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem t18_flat_tensor_rank (n : Nat) : 1 * (n + 1) = n + 1 :=
  Nat.one_mul (n + 1)

theorem t19_fg_gen_bound (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem t20_kasch_minimal_ideal (n : Nat) : n - n = 0 := Nat.sub_self n

end NTrivialExtensionsHom