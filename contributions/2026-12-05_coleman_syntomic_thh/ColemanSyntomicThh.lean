namespace ColemanSyntomicThh

theorem t01_nygaard_twist_shift (r : Int) : (r - 1) + 1 = r :=
  Int.sub_add_cancel r 1

theorem t02_classical_coleman_r1 : (1 : Int) - 1 = 0 := by rfl

theorem t03_etale_gm_shift : (1 : Int) - 1 = 0 := by rfl

theorem t04_tower_deg_mult (p n : Nat) :
    p ^ (n + 1) = p ^ n * p :=
  Nat.pow_succ p n

theorem t05_tau_frob_deg_div (p d : Nat) (hp : 0 < p) :
    (p * d) / p = d := by
  rw [Nat.mul_comm p d]
  exact Nat.mul_div_cancel d hp

theorem t06_tau_phi_mod (p d : Nat) : (p * d) % p = 0 :=
  Nat.mul_mod_right p d

theorem t07_miw_tower_deg (p n : Nat) (hp : 0 < p) :
    p ^ (n + 1) / p = p ^ n := by
  rw [Nat.pow_succ p n]
  exact Nat.mul_div_cancel (p ^ n) hp

theorem t08_trace_deg_odd_prime (p : Nat) (hp : 3 ≤ p) : 0 < p :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 2) hp

theorem t09_cyclotomic_field_deg (p n : Nat) (hn : 1 ≤ n) :
    p ^ n = p ^ (n - 1) * p := by
  have h : n = (n - 1) + 1 := (Nat.sub_add_cancel hn).symm
  have hpow : p ^ ((n - 1) + 1) = p ^ (n - 1) * p := Nat.pow_succ p (n - 1)
  calc p ^ n = p ^ ((n - 1) + 1) := by rw [← h]
    _ = p ^ (n - 1) * p := hpow

theorem t10_weight_shift_homological : (-1 : Int) + 1 = 0 := by rfl

theorem t11_syntomic_fibre_shift : (2 : Int) - 1 = 1 := by rfl

theorem t12_nygaard_fil0_full : (0 : Nat) + 0 = 0 := by rfl

theorem t13_cyclotomic_ramification_base (p : Nat) : p - 1 + 1 = p ∨ p = 0 := by
  cases p with
  | zero => right; rfl
  | succ k => left; rfl

theorem t14_tate_twist_sum (a b : Int) : a + b - b = a :=
  Int.add_sub_cancel a b

theorem t15_rho_proj_idx0 : (0 : Nat) < 3 := by decide

theorem t16_adams_power_step (p n : Nat) :
    p ^ n * p = p * p ^ n :=
  Nat.mul_comm (p ^ n) p

theorem t17_cyclotomic_p3_min : (3 : Nat) ≥ 3 := Nat.le_refl 3

theorem t18_cohom_deg_add (r : Int) : (r - 1) + 2 = r + 1 := by
  rw [Int.sub_eq_add_neg, Int.add_assoc r (-1) 2]
  rfl

theorem t19_q_dev_poly_const : (1 : Nat) * 1 = 1 := by rfl

theorem t20_f_gauge_base_change (n : Nat) : 1 * n = n :=
  Nat.one_mul n

end ColemanSyntomicThh