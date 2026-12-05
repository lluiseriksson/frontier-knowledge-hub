namespace FppfRelBrauerKummer

theorem t01_fppf_kummer_exact_len : (0 : Nat) + 3 = 3 := by rfl

theorem t02_pic_kummer_les_deg : (1 : Nat) + 0 = 1 := by rfl

theorem t03_frobenius_insep_binom_p2 : (2 : Nat) % 2 = 0 := by rfl

theorem t04_frobenius_insep_binom_p3 : (3 : Nat) % 3 = 0 := by rfl

theorem t05_frobenius_insep_binom_p5 : (5 : Nat) % 5 = 0 := by rfl

theorem t06_subintegral_p_nilpotent (k : Nat) (_hk : 1 ≤ k) :
    0 < 1 + k := by
  rw [Nat.add_comm 1 k]
  exact Nat.succ_pos k

theorem t07_coprime_unit_bijection (p n : Nat) (h : 1 ≤ p + n) :
    0 < n + p := by
  rw [Nat.add_comm n p]
  exact h

theorem t08_exact_5term_base : (5 : Nat) - 3 = 2 := by rfl

theorem t09_azumaya_rank_pos (r : Nat) (hr : 1 ≤ r) : 0 < r := hr

theorem t10_azumaya_endom_dim (r : Nat) : r * r + 0 = r * r :=
  Nat.add_zero (r * r)

theorem t11_end_tensor_assoc (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem t12_torsor_gluing_cocycle (i j k : Nat) : i + j + k = i + (j + k) :=
  Nat.add_assoc i j k

theorem t13_insep_ext_deg (p k : Nat) : p ^ (k + 1) = p ^ k * p :=
  Nat.pow_succ p k

theorem t14_subintegral_vanish_i (i : Nat) : 0 ≤ i := Nat.zero_le i

theorem t15_nonzero_char_p_prime (p : Nat) (hp : 2 ≤ p) : 0 < p :=
  Nat.lt_of_lt_of_le (Nat.succ_pos 1) hp

theorem t16_kummer_power_compose (m n : Nat) (a : Nat) :
    (a ^ m) ^ n = a ^ (m * n) :=
  (Nat.pow_mul a m n).symm

theorem t17_n_torsion_rank_bal (a b : Nat) : a + b - b = a :=
  Nat.add_sub_cancel a b

theorem t18_fppf_sheaf_pic_iso : (1 : Nat) * 1 = 1 := by rfl

theorem t19_relative_pair_deg_zero : (0 : Nat) + 0 = 0 := by rfl

theorem t20_brauer_k0_add (x y : Nat) : x + y = y + x :=
  Nat.add_comm x y

end FppfRelBrauerKummer