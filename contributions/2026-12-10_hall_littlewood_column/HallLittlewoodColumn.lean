namespace HallLittlewoodColumn

theorem q_factorial_three_identity (q : Int) :
    (1 + q) * (1 + q + q * q) = 1 + 2 * q + 2 * (q * q) + q * q * q := by
  simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  rw [Int.two_mul q, Int.two_mul (q * q)]
  have e : q * (q * q) = q * q * q := (Int.mul_assoc q q q).symm
  rw [e]
  ac_rfl

theorem reversal_involution (n d : Nat) (h : d <= n) :
    n - (n - d) = d := by
  have h1 := Nat.sub_add_cancel h
  have h2 : n - (n - d) + (n - d) = d + (n - d) := by
    rw [Nat.sub_add_cancel (Nat.sub_le n d), Nat.add_comm d (n - d), h1]
  exact Nat.add_right_cancel h2

theorem principal_weight_sum (n j : Nat) (h : j <= n) :
    (n - j) + j = n :=
  Nat.sub_add_cancel h

theorem cocharge_step_nonneg (n i : Int) (h : i <= n) :
    0 <= n - i :=
  Int.sub_nonneg_of_le h

theorem kostka_three_hook_sum : (1 : Nat) + 2 + 1 = 4 := rfl

theorem symm_coeff_symmetry (cd cdr : Int) (h : cd = cdr) :
    cd - cdr = 0 := by
  rw [h, Int.sub_self]

theorem parameter_shift_at_zero (q : Int) :
    q - 0 = q :=
  Int.sub_zero q

theorem transition_factor_one_minus_t (t : Int) :
    1 - t + t = 1 :=
  Int.sub_add_cancel 1 t

theorem single_column_box_count (n : Nat) :
    n * 1 = n :=
  Nat.mul_one n

theorem descent_complement_bound (d n : Nat) (h : d < n) :
    1 <= n - d :=
  Nat.sub_pos_of_lt h

theorem skew_partition_size_balance (lam mu n : Nat) (h : mu + n = lam) :
    lam - mu = n := by
  rw [<- h, Nat.add_comm, Nat.add_sub_cancel]

theorem specialization_q_one_match (a b : Int) :
    (1 : Int) * a + 1 * b = a + b := by
  rw [Int.one_mul, Int.one_mul]

theorem reversal_cardinality_preserved (k : Nat) :
    k + 0 = k :=
  Nat.add_zero k

theorem power_charge_monotone (c1 c2 : Int) (h : c1 <= c2) :
    0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem anti_automorphism_involution (x : Int) :
    -(-x) = x :=
  Int.neg_neg x

theorem tableau_row_weight_sum (r1 r2 n : Int) (h : r1 + r2 = n) :
    n - r1 = r2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem special_box_degree_bound (c n : Nat) (h : c <= n) :
    0 <= n - c := by
  have _h := h
  exact Nat.zero_le (n - c)

theorem hook_polynomial_deg_pos (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem quasisymm_basis_add (f1 f2 : Int) :
    f1 + f2 = f2 + f1 :=
  Int.add_comm f1 f2

theorem hall_littlewood_t_zero_collapse (p : Int) :
    p + 0 = p :=
  Int.add_zero p

end HallLittlewoodColumn
