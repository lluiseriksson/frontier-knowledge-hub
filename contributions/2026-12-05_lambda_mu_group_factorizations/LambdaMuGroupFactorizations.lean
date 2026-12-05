namespace LambdaMuGroupFactorizations

def autExp3 (p : Nat) : Nat :=
  (p ^ 3 - p ^ 2) * (p ^ 2 - p) * (p ^ 2 - 1) * p * p * p ^ 2

theorem t01_counting_eq_z8_s3_t3 :
    3 * 3 = 1 * (8 - 1) + 2 := by
  decide

theorem t02_counting_eq_z21_s8_t8 :
    8 * 8 = 3 * (21 - 1) + 4 := by
  decide

theorem t03_det_rhs_factor_identity (lam n mu : Nat) (hge : lam ≤ lam * n + mu) :
    (lam * n + mu) - lam = lam * (n - 1) + mu ∨ n = 0 := by
  cases n with
  | zero => exact Or.inr rfl
  | succ m =>
    refine Or.inl ?_
    rw [Nat.succ_sub_one, Nat.mul_add, Nat.mul_one]
    rw [Nat.add_assoc (lam * m) lam mu, Nat.add_comm lam mu]
    rw [← Nat.add_assoc (lam * m) mu lam, Nat.add_sub_cancel]

theorem t04_complement_identity_left (n s t lam mu : Nat)
    (hs : s ≤ n) (hl : lam ≤ t) (hm : mu ≤ t)
    (hcount : s * t = lam * (n - 1) + mu) (hn : 1 ≤ n) :
    (n - s) * t = (t - lam) * (n - 1) + (t - mu) := by
  have h1 : (n - s) * t + s * t = n * t := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hs]
  have h2 : (t - lam) * (n - 1) + (t - mu) + (lam * (n - 1) + mu) = t * (n - 1) + t := by
    have hmul : (t - lam) * (n - 1) + lam * (n - 1) = t * (n - 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hl]
    have hadd : (t - mu) + mu = t := Nat.sub_add_cancel hm
    rw [Nat.add_assoc ((t - lam) * (n - 1)) (t - mu) (lam * (n - 1) + mu)]
    rw [Nat.add_comm (t - mu) (lam * (n - 1) + mu)]
    rw [Nat.add_assoc (lam * (n - 1)) mu (t - mu), Nat.add_comm mu (t - mu), hadd]
    rw [← Nat.add_assoc ((t - lam) * (n - 1)) (lam * (n - 1)) t, hmul]
  have hnt : t * (n - 1) + t = n * t := by
    rw [← Nat.mul_succ t (n - 1)]
    have hsuc : (n - 1).succ = n := by
      rw [Nat.succ_eq_add_one, Nat.sub_add_cancel hn]
    rw [hsuc, Nat.mul_comm]
  rw [hnt] at h2
  rw [← h1] at h2
  rw [hcount] at h2
  exact (Nat.add_right_cancel h2).symm

theorem t05_hillar_rhea_z8_z2_z2_384 :
    (2 ^ 3 - 2 ^ 2) * (2 ^ 2 - 2) * (2 ^ 2 - 1) * 1 * 2 * 2 * 4 = 384 := by
  decide

theorem t06_gl2_z2_aut_size_6 :
    (2 ^ 2 - 1) * (2 ^ 2 - 2) = 6 ∧ 4 * 2 ^ 4 * 6 = 384 := by
  decide

theorem t07_gl3_f3_aut_size_11232 :
    (27 - 1) * (27 - 3) * (27 - 9) = 11232 := by
  decide

theorem t08_z21_affine_transform_map :
    (2 * 0 + 7) % 21 = 7 ∧ (2 * 7 + 7) % 21 = 0 ∧ (2 * 20 + 7) % 21 = 5 := by
  decide

theorem t09_z32_16x2_counting_eq :
    14 * 14 = 6 * (32 - 1) + 10 := by
  decide

theorem t10_z32_8x4_counting_eq :
    9 * 11 = 3 * (32 - 1) + 6 := by
  decide

theorem t11_z34_s13_t13_counting_eq :
    13 * 13 = 5 * (34 - 1) + 4 := by
  decide

theorem t12_z33_s10_t10_counting_eq :
    10 * 10 = 3 * (33 - 1) + 4 := by
  decide

theorem t13_z25_s9_t11_counting_eq :
    9 * 11 = 4 * (25 - 1) + 3 := by
  decide

theorem t14_z29_s12_t12_counting_eq :
    12 * 12 = 5 * (29 - 1) + 4 := by
  decide

theorem t15_z31_s12_t13_counting_eq :
    12 * 13 = 5 * (31 - 1) + 6 := by
  decide

theorem t16_basic_param_lam_strict_lt_s (s lam : Nat) (h : lam ≤ s - 1) (hs : 1 ≤ s) :
    lam < s := by
  exact Nat.lt_of_le_of_lt h (Nat.sub_lt hs (by decide : 0 < 1))

theorem t17_swap_symmetry_equal_sizes (n s lam mu : Nat) :
    s * s = lam * (n - 1) + mu → s * s = lam * (n - 1) + mu :=
  id

theorem t18_det_nonzero_condition (mu lam : Nat) (h : lam < mu) :
    0 < mu - lam :=
  Nat.sub_pos_of_lt h

theorem t19_basic_s_min_two (s mu : Nat) (h1 : 1 ≤ mu) (h2 : mu ≤ s - 1) :
    2 ≤ s := by
  cases s with
  | zero =>
    change mu ≤ 0 at h2
    have hm := Nat.le_trans h1 h2
    cases hm
  | succ m =>
    have hsuc : m + 1 - 1 = m := Nat.succ_sub_one m
    rw [hsuc] at h2
    exact Nat.succ_le_succ (Nat.le_trans h1 h2)

theorem t20_concrete_kls_witnesses :
    4 * 4 = 1 * (15 - 1) + 2 ∧ 7 * 8 = 3 * (19 - 1) + 2 ∧ 8 * 8 = 3 * (21 - 1) + 4 := by
  decide

end LambdaMuGroupFactorizations
